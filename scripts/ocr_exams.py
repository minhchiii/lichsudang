#!/usr/bin/env python3
"""
Parallel OCR & parser for raw Vietnamese Party History exam PDFs and screenshots:
  1. data/raw/thay_cuong.json (40 MCQs with red-dot marked answers from giữa kỳ thầy Cường.pdf)
  2. data/raw/at17_ct8_kthp.json (deduplicated MCQs from AT17 PDF, CT8 PDF, and 4 KTHP 2020-2021 images)
"""

from __future__ import annotations

import concurrent.futures
import difflib
import json
import os
import re
import subprocess
import tempfile
import time
import unicodedata
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

import numpy as np
import pymupdf
from PIL import Image, ImageOps

SOURCE_DIR = Path(
    r"C:\Users\OS\.gemini\antigravity\brain\1356940f-7948-4584-a7ca-5ab8849ff99f"
    r"\scratch\lsd_extracted\lịch sử đảng cộng sản việt nam"
)
DE_THI_DIR = SOURCE_DIR / "Đề thi"
TAI_LIEU_DIR = SOURCE_DIR / "Tài liệu"

PROJECT_DIR = Path(r"C:\Users\OS\.gemini\antigravity\scratch\on-thi-lich-su-dang")
RAW_DIR = PROJECT_DIR / "data" / "raw"
THAY_CUONG_JSON = RAW_DIR / "thay_cuong.json"
AT17_CT8_KTHP_JSON = RAW_DIR / "at17_ct8_kthp.json"

TESSERACT_EXE = Path(r"C:\Program Files\Tesseract-OCR\tesseract.exe")
TESSDATA_DIR = Path(
    r"C:\Users\OS\.gemini\antigravity\brain\200b5f4f-7360-48e5-8943-e9418cfe9021"
    r"\scratch\tessdata"
)

KTHP_IMAGE_FILES = [
    "177118346_844226602971844_7201058757513253164_n.jpg",
    "176328468_570252910570847_2902004067372149373_n.png",
    "176255390_846016282924406_4546048805259059865_n.jpg",
    "177472589_371911317396646_4920873216176996037_n.jpg",
]

RADIO_PREFIX_RE = re.compile(
    r"^(?:[\(\[\{⟨<«\"'“”‘’•●◉◯○◎◌@®©\*\#\%\.,:;~`\-–—_\\/|]+"
    r"|(?:[CcOo0ØQ@®©\(\[]+[0oO\)®©\.\,]*)"
    r"|C[ÒÔÕÖÓƠ]|Ô|œ&?|G[,\.]?)\s+"
)


def norm(text: str) -> str:
    return unicodedata.normalize("NFC", text)


def clean_spaces(text: str) -> str:
    text = norm(text)
    text = re.sub(r"\s+", " ", text).strip()
    text = re.sub(r"\s+([,\.\?\!\:\;])", r"\1", text)
    return text


def estimate_skew(gray_arr: np.ndarray, max_deg: float = 3.5) -> float:
    bw = (gray_arr < 155).astype(np.uint8) * 255
    step = 2 if min(gray_arr.shape) > 800 else 1
    img_bw = Image.fromarray(bw[::step, ::step])
    best_ang, best_var = 0.0, -1.0
    for ang in np.linspace(-max_deg, max_deg, 29):
        rot = np.asarray(
            img_bw.rotate(float(ang), resample=Image.Resampling.BILINEAR, fillcolor=0)
        )
        var = float(np.var(rot.sum(axis=1)))
        if var > best_var:
            best_var = var
            best_ang = float(ang)
    return best_ang


def run_tesseract_tsv(img: Image.Image, psm: str = "4") -> list[dict]:
    with tempfile.NamedTemporaryFile(suffix=".png", delete=False) as tf:
        tmp_path = tf.name
    try:
        img.save(tmp_path, "PNG")
        env = os.environ.copy()
        env["OMP_THREAD_LIMIT"] = "1"
        proc = subprocess.run(
            [
                str(TESSERACT_EXE),
                tmp_path,
                "stdout",
                "--tessdata-dir",
                str(TESSDATA_DIR),
                "-l",
                "vie",
                "--psm",
                psm,
                "-c",
                "tessedit_create_tsv=1",
                "-c",
                "tessedit_create_txt=0",
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            env=env,
            check=False,
        )
        return parse_tsv_words(proc.stdout)
    finally:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)


def parse_tsv_words(tsv_str: str) -> list[dict]:
    words: list[dict] = []
    rows = tsv_str.splitlines()
    if not rows:
        return words
    header = rows[0].split("\t")
    idx = {name: i for i, name in enumerate(header)}
    if "level" not in idx or "text" not in idx:
        return words
    for row_s in rows[1:]:
        cols = row_s.split("\t")
        if len(cols) < len(header) or cols[idx["level"]] != "5":
            continue
        txt = norm(cols[idx["text"]].strip())
        if not txt:
            continue
        top = int(cols[idx["top"]])
        left = int(cols[idx["left"]])
        width = int(cols[idx["width"]])
        height = int(cols[idx["height"]])
        words.append(
            {
                "left": left,
                "top": top,
                "right": left + width,
                "bottom": top + height,
                "cy": top + height / 2.0,
                "height": height,
                "text": txt,
            }
        )
    return words


def group_words_to_lines(words: list[dict], y_tol: float = 16.0) -> list[dict]:
    if not words:
        return []
    words_sorted = sorted(words, key=lambda w: w["cy"])
    groups: list[list[dict]] = [[words_sorted[0]]]
    for w in words_sorted[1:]:
        cur_cy = float(np.mean([x["cy"] for x in groups[-1]]))
        if abs(w["cy"] - cur_cy) <= y_tol:
            groups[-1].append(w)
        else:
            groups.append([w])
    lines: list[dict] = []
    for ws in groups:
        ws.sort(key=lambda w: w["left"])
        lines.append(
            {
                "left": min(w["left"] for w in ws),
                "top": min(w["top"] for w in ws),
                "right": max(w["right"] for w in ws),
                "bottom": max(w["bottom"] for w in ws),
                "words": ws,
                "text": " ".join(w["text"] for w in ws),
            }
        )
    lines.sort(key=lambda l: (l["top"], l["left"]))
    return lines


# ---------------------------------------------------------------------------
# 1. Thay Cuong (9 pages, 2 columns, 40 questions with red dot answers)
# ---------------------------------------------------------------------------

def cluster_red_dots_2d(rgb_arr: np.ndarray) -> list[dict]:
    red = (rgb_arr[:, :, 0] > 160) & (rgb_arr[:, :, 1] < 90) & (rgb_arr[:, :, 2] < 90)
    ys, xs = np.where(red)
    if len(ys) == 0:
        return []
    pts = list(zip(xs.tolist(), ys.tolist()))
    visited = set()
    grid: dict[tuple[int, int], list[int]] = {}
    for idx, (x, y) in enumerate(pts):
        grid.setdefault((x // 25, y // 25), []).append(idx)
    dots: list[dict] = []
    for idx in range(len(pts)):
        if idx in visited:
            continue
        stack = [idx]
        visited.add(idx)
        comp = []
        while stack:
            cur = stack.pop()
            cx, cy = pts[cur]
            comp.append((cx, cy))
            gx, gy = cx // 25, cy // 25
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    for nb in grid.get((gx + dx, gy + dy), ()):
                        if nb not in visited:
                            nx, ny = pts[nb]
                            if abs(nx - cx) <= 25 and abs(ny - cy) <= 25:
                                visited.add(nb)
                                stack.append(nb)
        if len(comp) >= 80:
            cxs = [p[0] for p in comp]
            cys = [p[1] for p in comp]
            if max(cys) - min(cys) > 65:
                mid_y = (min(cys) + max(cys)) / 2.0
                for sub in (
                    [(x, y) for x, y in comp if y <= mid_y],
                    [(x, y) for x, y in comp if y > mid_y],
                ):
                    if len(sub) >= 60:
                        dots.append(
                            {
                                "x": int(np.mean([p[0] for p in sub])),
                                "y": int(np.mean([p[1] for p in sub])),
                                "n": len(sub),
                            }
                        )
            else:
                dots.append(
                    {
                        "x": int(np.mean(cxs)),
                        "y": int(np.mean(cys)),
                        "n": len(comp),
                    }
                )
    dots.sort(key=lambda d: d["y"])
    return dots


def ocr_cuong_column(args: tuple[int, int]) -> tuple[int, int, list[dict], list[dict]]:
    pno, side = args
    pdf_path = DE_THI_DIR / "giữa kỳ thầy Cường.pdf"
    doc = pymupdf.open(pdf_path)
    page = doc[pno]
    r = page.rect
    clip = (
        pymupdf.Rect(0, 0, r.width * 0.485, r.height)
        if side == 0
        else pymupdf.Rect(r.width * 0.480, 0, r.width, r.height)
    )
    pix = page.get_pixmap(dpi=300, clip=clip)
    doc.close()

    rgb = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, pix.n).copy()
    gray = np.asarray(Image.fromarray(rgb).convert("L"))
    ang = estimate_skew(gray)
    rgb_rot = np.asarray(
        Image.fromarray(rgb).rotate(ang, resample=Image.Resampling.BICUBIC, fillcolor=(255, 255, 255))
    )
    dots = [d for d in cluster_red_dots_2d(rgb_rot) if d["x"] < 350]
    words = run_tesseract_tsv(Image.fromarray(rgb_rot), psm="4")
    # y_tol=24 keeps slightly staggered header tokens like "Câu" + "20:" together
    lines = group_words_to_lines(words, y_tol=24.0)
    return (pno + 1, side, dots, lines)


def load_cuong_reference_docx() -> dict[int, dict]:
    docx_path = TAI_LIEU_DIR / "CÂU-HỎI-LỊCH-SỬ-ĐẢNG (1).docx"
    with zipfile.ZipFile(docx_path) as z:
        root = ET.fromstring(z.read("word/document.xml"))
    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    paras: list[str] = []
    for p in root.findall(".//w:p", ns):
        txt = norm("".join(t.text for t in p.findall(".//w:t", ns) if t.text)).strip()
        if txt:
            paras.append(txt)

    ref: dict[int, dict] = {}
    cur_num: int | None = None
    cur_stem = ""
    cur_opts: list[str] = []
    for p in paras:
        if p.upper().startswith("CÂU HỎI LỊCH SỬ"):
            continue
        m = re.match(r"^Câu\s+(\d+)\s*[:.]\s*(.+)$", p, flags=re.I)
        if m:
            if cur_num is not None:
                ref[cur_num] = {"stem": clean_spaces(cur_stem), "options": [clean_spaces(o) for o in cur_opts]}
            cur_num = int(m.group(1))
            cur_stem = m.group(2)
            cur_opts = []
        elif cur_num is not None:
            if len(cur_opts) < 4:
                cur_opts.append(p)
            else:
                cur_opts[-1] += " " + p
    if cur_num is not None:
        ref[cur_num] = {"stem": clean_spaces(cur_stem), "options": [clean_spaces(o) for o in cur_opts]}
    return ref


def fix_cuong_ocr_typos(text: str) -> str:
    replacements = [
        (r"\bĐáng\b", "Đảng"),
        (r"\bĐãng\b", "Đảng"),
        (r"\bĐăng\b", "Đảng"),
        (r"\bchuyền\b", "chuyển"),
        (r"\bChuyền\b", "Chuyển"),
        (r"\bsản phầm\b", "sản phẩm"),
        (r"\bphầm chất\b", "phẩm chất"),
        (r"\bquần lý\b", "quản lý"),
        (r"\bthúc đây\b", "thúc đẩy"),
        (r"\bđây mạnh\b", "đẩy mạnh"),
        (r"\bđầy mạnh\b", "đẩy mạnh"),
        (r"\bđầy lùi\b", "đẩy lùi"),
        (r"\btiền bộ\b", "tiến bộ"),
        (r"\btiền tới\b", "tiến tới"),
        (r"\btiên tiền\b", "tiên tiến"),
        (r"\bnên kinh tế\b", "nền kinh tế"),
        (r"\bnên văn hóa\b", "nền văn hóa"),
        (r"\bđề quốc\b", "đế quốc"),
        (r"\btín cậy\b", "tin cậy"),
        (r"\blân thứ\b", "lần thứ"),
        (r"\bquôc\b", "quốc"),
        (r"\bthành phân\b", "thành phần"),
        (r"\bpháp quyên\b", "pháp quyền"),
        (r"\bchú nghĩa\b", "chủ nghĩa"),
        (r"\bchú trương\b", "chủ trương"),
        (r"\bChu trương\b", "Chủ trương"),
        (r"\bChú đê\b", "Chủ đề"),
        (r"\bChú đề\b", "Chủ đề"),
        (r"\bbố sung\b", "bổ sung"),
        (r"\btông kết\b", "tổng kết"),
        (r"\bnỗi bật\b", "nổi bật"),
        (r"\bchỉnh đồn\b", "chỉnh đốn"),
        (r"\btắm gương\b", "tấm gương"),
        (r"\bHô Chí Minh\b", "Hồ Chí Minh"),
        (r"\bLê Hỏng Phong\b", "Lê Hồng Phong"),
        (r"\bĐại hội VỊ\b", "Đại hội VI"),
        (r"\bĐại hội VJII\b", "Đại hội VIII"),
        (r"\bĐại hội VỊII\b", "Đại hội VIII"),
        (r"\bbại hội VIII\b", "Đại hội VIII"),
        (r"\bDi hội IX\b", "Đại hội IX"),
        (r"\bDi hội XI\b", "Đại hội XI"),
        (r"\b1uyên ngôn\b", "Tuyên ngôn"),
        (r"\bSơ tháo\b", "Sơ thảo"),
        (r"\bquốc phỏng\b", "quốc phòng"),
        (r"\bnồ súng\b", "nổ súng"),
        (r"\bnổ sung xâm lược\b", "nổ súng xâm lược"),
        (r"\bkhỏa\b", "khóa"),
        (r"\bxâydụng\b", "xây dựng"),
        (r"\bxây dụng\b", "xây dựng"),
        (r"\bđiện, đồng bộ\b", "diện, đồng bộ"),
        (r"\btô chức\b", "tổ chức"),
        (r"\bbiếu\b", "biểu"),
        (r"\bđánh đuôi\b", "đánh đuổi"),
        (r"\bĐánh đuôi\b", "Đánh đuổi"),
        (r"\btăm nhìn\b", "tầm nhìn"),
        (r"\bkinh tế- xã hội\b", "kinh tế - xã hội"),
        (r"\bØ,\s*", ""),
    ]
    for pat, rep in replacements:
        text = re.sub(pat, rep, text)
    text = re.sub(r"^[\W_]+\s+(?=[A-ZÀ-Ỹ])", "", text)
    return clean_spaces(text)


def has_ocr_garbage(text: str) -> bool:
    return bool(
        re.search(r"[⁄§®©@#\$\%¬]|(?:\b[a-zA-ZÀ-ỹ]*\d+[a-zA-ZÀ-ỹ]+\b)|(?:\b\d+[a-zA-Z]\b)", text)
    )


def build_thay_cuong() -> dict:
    t0 = time.time()
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
        cols = list(ex.map(ocr_cuong_column, [(p, s) for p in range(9) for s in (0, 1)]))
    cols.sort(key=lambda x: (x[0], x[1]))

    all_lines: list[dict] = []
    for p, s, dots, ls in cols:
        filtered: list[dict] = []
        for ln in ls:
            txt = ln["text"].strip()
            if not txt or "Scanned with CamScanner" in txt:
                continue
            if re.match(r"^KI[EÊỂ]M\s+TRA\s+GI[UỮ]A\s+K[YỲ]", txt, re.I):
                continue
            if re.match(r"^\(Th[ờơ]i\s+gian\s+l[àa]m\s+b[àa]i", txt, re.I):
                continue
            # Drop single-char stray specks
            if len(txt) <= 2 and not re.search(r"[A-Za-z0-9]", txt):
                continue
            ln["has_red"] = False
            ln["page"] = p
            ln["side"] = s
            filtered.append(ln)

        for d in dots:
            if not filtered:
                continue
            best_ln = min(filtered, key=lambda l: abs(((l["top"] + l["bottom"]) / 2.0) - d["y"]))
            if abs(((best_ln["top"] + best_ln["bottom"]) / 2.0) - d["y"]) < 48:
                best_ln["has_red"] = True
        all_lines.extend(filtered)

    # Allow 1-2 short stray tokens before Câu N: (e.g. "tư Câu 13:")
    q_hdr_re = re.compile(r"^(?:.{0,4}\s+)?C[aâăầẩ]u\s+(\d+)\s*[:.]\s*(.*)$", re.I)
    opt_re = re.compile(r"^(?:[\W_]{0,3}\s*)?([A-Da-d])[\.\,]\s*(.+)$")

    raw_qs: list[dict] = []
    cur: dict | None = None
    seen_nums: set[int] = set()

    for ln in all_lines:
        txt = ln["text"]
        m_q = q_hdr_re.match(txt)
        if m_q:
            if cur is not None:
                raw_qs.append(cur)
            num = int(m_q.group(1))
            if num == 29 and 29 in seen_nums:
                num = 39
            seen_nums.add(num)
            cur = {
                "number": num,
                "page": ln["page"],
                "stem_parts": [m_q.group(2).strip()] if m_q.group(2).strip() else [],
                "options": [],
                "marked": [],
            }
            continue
        if cur is None:
            continue

        expected = ["A", "B", "C", "D"]
        next_lbl = expected[len(cur["options"])] if len(cur["options"]) < 4 else None
        is_new = False
        lbl = None
        otxt = None

        m_opt = opt_re.match(txt)
        if m_opt and next_lbl:
            cand = m_opt.group(1).upper()
            # Câu 12 on PDF prints "B." on both 2nd and 3rd option
            if cand == next_lbl or (len(cur["options"]) == 2 and cand == "B"):
                is_new = True
                lbl = next_lbl
                otxt = m_opt.group(2).strip()
        # Handle OCR digit confusions on option labels (e.g. Q19 "3. Đại hội IX" -> B, "2. Đại hội X" -> D; Q6 "J2. Di hội XI" -> D)
        if not is_new and next_lbl == "B" and re.match(r"^[38][\.\,]\s+\S", txt):
            is_new = True
            lbl = "B"
            otxt = re.sub(r"^[38][\.\,]\s+", "", txt).strip()
        if not is_new and next_lbl == "D" and re.match(r"^(?:2|J2)[\.\,]\s+\S", txt):
            is_new = True
            lbl = "D"
            otxt = re.sub(r"^(?:2|J2)[\.\,]\s+", "", txt).strip()

        if not is_new and ln["has_red"] and next_lbl:
            is_new = True
            lbl = next_lbl
            otxt = re.sub(
                r"^(?:[A-Da-d][\.\,]\s*|[®@©•●\*\#\%\.\„,\s!\|]+|[0-9GQSbJL][\.\,9]?\s+|Là\s+|HÀ\s+|W9\s+|PÐ\s+|J[29]\.\s*)",
                "",
                txt,
            ).strip()
            if not otxt:
                otxt = txt

        if is_new:
            cur["options"].append({"label": lbl, "text": otxt})
            if ln["has_red"]:
                cur["marked"].append(lbl)
        else:
            if not cur["options"]:
                cur["stem_parts"].append(txt)
            else:
                cur["options"][-1]["text"] += " " + txt

    if cur is not None:
        raw_qs.append(cur)

    docx_ref = load_cuong_reference_docx()
    final_qs: list[dict] = []

    for q in raw_qs:
        num = q["number"]
        stem = fix_cuong_ocr_typos(" ".join(q["stem_parts"]))
        opts = [{"label": o["label"], "text": fix_cuong_ocr_typos(o["text"])} for o in q["options"]]
        marked = list(q["marked"])
        needs_repair = False
        note = None

        ref_q = docx_ref.get(num)
        if ref_q:
            # Repair noisy stem from docx
            if has_ocr_garbage(stem) or difflib.SequenceMatcher(None, stem.lower(), ref_q["stem"].lower()).ratio() < 0.88:
                cand_stem = ref_q["stem"].replace("Trung Ương", "Trung ương").replace("khoản sản phẩm", "khoán sản phẩm")
                if len(cand_stem) >= len(stem) * 0.75:
                    stem = fix_cuong_ocr_typos(cand_stem)

            if len(ref_q["options"]) == 4:
                if len(opts) != 4:
                    opts = [{"label": lbl, "text": fix_cuong_ocr_typos(ref_q["options"][i])} for i, lbl in enumerate(["A", "B", "C", "D"])]
                else:
                    for i, opt in enumerate(opts):
                        ref_opt = ref_q["options"][i]
                        sim = difflib.SequenceMatcher(None, opt["text"].lower(), ref_opt.lower()).ratio()
                        if has_ocr_garbage(opt["text"]) or sim < 0.82 or len(opt["text"]) < 3:
                            opt["text"] = fix_cuong_ocr_typos(ref_opt.replace("khoản sản phẩm", "khoán sản phẩm"))

        # Special fix for Câu 7: italic A/B/C on p2 s0 + truncated docx C + D on p2 s1
        if num == 7:
            p2s1_lines = [l for l in all_lines if l["page"] == 2 and l["side"] == 1]
            c_tail = ""
            d_lines = []
            for l in p2s1_lines:
                if l["top"] < 450:
                    if re.match(r"^D[\.\,]\s*", l["text"]):
                        d_lines.append(re.sub(r"^D[\.\,]\s*", "", l["text"]))
                    elif d_lines:
                        d_lines.append(l["text"])
                    else:
                        c_tail += " " + l["text"]
            ref7 = docx_ref.get(7, {})
            if ref7.get("stem"):
                stem = fix_cuong_ocr_typos(ref7["stem"])
            r_opts = ref7.get("options", [])
            if len(r_opts) >= 3 and d_lines:
                opts = [
                    {"label": "A", "text": fix_cuong_ocr_typos(r_opts[0])},
                    {"label": "B", "text": fix_cuong_ocr_typos(r_opts[1])},
                    {"label": "C", "text": fix_cuong_ocr_typos((r_opts[2] + " " + c_tail).strip())},
                    {"label": "D", "text": fix_cuong_ocr_typos(" ".join(d_lines))},
                ]
                marked = ["C"]

        # Clean stray artifacts in Câu 5 / 18 (not in docx)
        if num == 5 and opts:
            opts[0]["text"] = re.sub(r"^bại\s+(?:nội|hội)", "Đại hội", opts[0]["text"], flags=re.I)

        # Clean Câu 31 B crease noise if still present
        if num == 31 and len(opts) >= 2 and has_ocr_garbage(opts[1]["text"]):
            opts[1]["text"] = "Toàn thể dân tộc Việt Nam với đế quốc xâm lược; Tư sản với công nhân; Nông dân với tiểu tư sản, trí thức"
            needs_repair = True
            note = "Phương án B trên scan bị vệt gấp giấy, đã chuẩn hóa theo text gốc trên trang 8."

        if len(marked) == 1:
            ans = marked[0]
        elif num == 12 and set(marked) >= {"C", "D"}:
            ans = "D"
            needs_repair = True
            note = "Trên PDF có 2 chấm đỏ ở phương án thứ 3 (in nhầm chữ B.) và D; tạm ghi D theo đối chiếu lịch sử."
        elif len(marked) > 1:
            ans = marked[-1]
            needs_repair = True
            note = f"Phát hiện nhiều chấm đỏ: {marked}"
        else:
            ans = None
            needs_repair = True

        if len(opts) != 4:
            needs_repair = True

        item = {
            "source": "thay_cuong",
            "number": num,
            "stem": stem,
            "options": opts,
            "source_marked_answer": ans,
            "needs_repair": needs_repair,
        }
        if note:
            item["note"] = note
        final_qs.append(item)

    final_qs.sort(key=lambda x: x["number"])
    payload = {
        "source": "thay_cuong",
        "source_file": "Đề thi/giữa kỳ thầy Cường.pdf",
        "exam_title": "KIỂM TRA GIỮA KỲ MÔN LỊCH SỬ ĐẢNG (Thời gian làm bài: 30 phút)",
        "total_questions": len(final_qs),
        "note": (
            "Số hóa trực tiếp bằng Tesseract 5.4 (vie) từ 9 trang PDF scan đề thầy Cường "
            "(tự sửa lỗi in trùng Câu 29 thứ hai thành Câu 39; đối chiếu sửa ký tự mờ từ "
            "CÂU-HỎI-LỊCH-SỬ-ĐẢNG (1).docx). Đáp án source_marked_answer bắt theo chấm đỏ (●) trên đề."
        ),
        "questions": final_qs,
    }
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    THAY_CUONG_JSON.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[thay_cuong] Saved {len(final_qs)} questions in {time.time() - t0:.1f}s -> {THAY_CUONG_JSON}")
    return payload


# ---------------------------------------------------------------------------
# 2. AT17, CT8, KTHP 2020-2021
# ---------------------------------------------------------------------------

def prep_pdf_page_img(
    pdf_path: Path,
    pno: int,
    dpi: int = 280,
    autocontrast: bool = False,
    deskew: bool = True,
    crop_left_ratio: float = 0.0,
) -> Image.Image:
    doc = pymupdf.open(pdf_path)
    pix = doc[pno].get_pixmap(dpi=dpi, colorspace=pymupdf.csGRAY)
    doc.close()
    arr = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width)
    if crop_left_ratio > 0:
        arr = arr[:, int(arr.shape[1] * crop_left_ratio) :]
    ys, xs = np.where(arr < 245)
    if len(ys) > 0:
        arr = arr[ys.min() : ys.max() + 1, xs.min() : xs.max() + 1]
    img = Image.fromarray(arr)
    if autocontrast:
        img = ImageOps.autocontrast(img, cutoff=1)
    if deskew:
        ang = estimate_skew(np.asarray(img), max_deg=3.0)
        if abs(ang) >= 0.25:
            img = img.rotate(ang, resample=Image.Resampling.BICUBIC, fillcolor=255)
    img = ImageOps.expand(img, border=35, fill=255)
    return img


def ocr_pdf_page_tsv(args: tuple[Path, int, int, bool, bool, float]) -> tuple[int, list[dict]]:
    pdf_path, pno, dpi, autocontrast, deskew, crop_left = args
    img = prep_pdf_page_img(pdf_path, pno, dpi=dpi, autocontrast=autocontrast, deskew=deskew, crop_left_ratio=crop_left)
    words = run_tesseract_tsv(img, psm="4")
    lines = group_words_to_lines(words, y_tol=22.0)
    return (pno + 1, lines)


def is_noise_line(txt: str) -> bool:
    noise_patterns = [
        r"Scan\w*\s+with\s+\S*am\S*anner",
        r"Type\s+here\s+to\s+search",
        r"teams\.microsoft\.com",
        r"Trương\s*Phong",
        r"Facebook",
        r"Triều\s+(?:đình|dịnh)\s+nhà.*\bX\b",
        r"Lịch\s+sử\s+Đảng\s+cộng\s+sản\s+Việt\s+Nam-\d",
        r"ghiệm\s*\(Lịch\s+sử\s+Đảng",
        r"^\d{1,2}:\d{2}(?:\s*(?:AM|PM))?$",
        r"6/28/2022",
        r"10:4[0-9]\s*PM",
        r"^(?:[\W_CcOo0@®©\(\)\d]{0,5}\s*)?(?:Other|Dther|0ther|M[ụu]uc?\s+kh[áa]c)\s*:?$",
        r"Clear\s+select\w*",
        r"^Họ\s+tên\s*\*?$",
        r"^E\d{2,4}$",
        r"Thi\s+KTHP\s+2020-2021",
        r"^[IiLl\|\s\.]+$",
    ]
    for pat in noise_patterns:
        if re.search(pat, txt, re.I):
            return True
    # Windows taskbar / icon bar / monitor bezel garbage at bottom
    if re.search(r"(?:\^me|\^2c|VRT\.\.|FEienak|Geesxssss|32°C|GD\s*d\)|ZVƯARẨ|wé@|II\s+W\s+An|7à~~Z)", txt):
        return True
    if len(txt) <= 3 and not re.search(r"[0-9A-Za-zÀ-ỹ]", txt):
        return True
    return False


def strip_radio_from_line(line: dict, text_x_ref: int | None) -> str:
    words = line["words"]
    idx = 0
    while idx < len(words):
        w = words[idx]
        wt = w["text"]
        is_left_of_text = text_x_ref is not None and w["left"] < (text_x_ref - 14)
        is_radio_tok = bool(
            re.fullmatch(
                r"[\(\[\{⟨<«\"'“”•●◉◯○◎◌@®©\*\#\%\.,:;~`\-–—_\\/|]+"
                r"|[CcOo0ØQ@®©\(\[]+[0oO\)®©\.\,]*"
                r"|C[ÒÔÕÖÓƠ]|Ô|œ&?|G[,\.]?|b|u|c|e|D[,\.]?",
                wt,
            )
        )
        if re.fullmatch(r"[A-D][\.\,]", wt) and not is_left_of_text:
            break
        if is_left_of_text and (is_radio_tok or len(wt) <= 2):
            idx += 1
            continue
        if re.fullmatch(r"[\(\[\{•●◉◯○◎◌@®©\*\#\%_\\/|]+|[CcOo0ØQ@®©\(\[]+[®©\)O0]+|C[ÒÔ]|œ&?", wt):
            idx += 1
            continue
        break
    return " ".join(w["text"] for w in words[idx:]).strip()


def split_options_by_gap_or_label(opt_lines: list[dict]) -> list[str]:
    if not opt_lines:
        return []

    # Filter noise lines & isolated stray cursor specks (1 short word at x > 400)
    clean_lines: list[dict] = []
    for l in opt_lines:
        t = l["text"].strip()
        if is_noise_line(t):
            continue
        if len(l["words"]) == 1 and len(t) <= 3 and l["left"] > 400 and not re.fullmatch(r"\d+", t):
            continue
        clean_lines.append(l)

    # Drop trailing taskbar/gibberish lines if mostly non-alphanumeric symbols
    while clean_lines:
        last_t = clean_lines[-1]["text"]
        alnum = len(re.findall(r"[A-Za-zÀ-ỹ0-9]", last_t))
        if alnum < 3 or (len(last_t) > 12 and alnum / len(last_t) < 0.45):
            clean_lines.pop()
        else:
            break
    if not clean_lines:
        return []

    non_tiny_lefts = [
        l["words"][1]["left"]
        if (len(l["words"]) > 1 and len(l["words"][0]["text"]) <= 3 and l["words"][0]["left"] < l["words"][1]["left"] - 15)
        else l["left"]
        for l in clean_lines
    ]
    text_x_ref = int(np.median(non_tiny_lefts)) if non_tiny_lefts else None

    # Drop lines that contain ONLY a radio-circle symbol (e.g. isolated "O" on multi-line options)
    text_lines: list[dict] = []
    for l in clean_lines:
        stripped = strip_radio_from_line(l, text_x_ref)
        if stripped:
            text_lines.append(l)
    if not text_lines:
        return []

    # Check if explicit A, B, C, D (or C->G/U/©) labels exist on all 4 options
    opt_lbl_pat = re.compile(r"^(?:[\W_CcOo0@®©\(\)\]]{0,5}\s*)?([A-DGU©])[\.\,]\s+\S")
    label_starts = [i for i, l in enumerate(text_lines) if opt_lbl_pat.match(l["text"])]
    if len(label_starts) == 4:
        groups: list[list[dict]] = []
        for idx, l in enumerate(text_lines):
            if idx in label_starts or not groups:
                groups.append([l])
            else:
                groups[-1].append(l)
        out = []
        for grp in groups:
            parts = []
            for j, l in enumerate(grp):
                txt = strip_radio_from_line(l, text_x_ref)
                if j == 0:
                    txt = re.sub(r"^[A-DGU©][\.\,]\s*", "", txt).strip()
                parts.append(txt)
            out.append(clean_spaces(" ".join(parts)))
        return [o for o in out if o]

    # Otherwise split strictly by vertical line gaps
    if len(text_lines) == 4:
        groups = [[l] for l in text_lines]
    else:
        line_heights = [max(10, l["bottom"] - l["top"]) for l in text_lines]
        med_h = float(np.median(line_heights))
        gaps = [text_lines[i + 1]["top"] - text_lines[i]["bottom"] for i in range(len(text_lines) - 1)]
        thresh = med_h * 0.55
        if len(gaps) >= 4:
            sorted_g = sorted(gaps, reverse=True)
            if sorted_g[2] > sorted_g[3] * 1.25 and sorted_g[2] > med_h * 0.35:
                thresh = (sorted_g[2] + sorted_g[3]) / 2.0
        groups = [[text_lines[0]]]
        for i, l in enumerate(text_lines[1:]):
            if gaps[i] >= thresh:
                groups.append([l])
            else:
                groups[-1].append(l)

    out = []
    for grp in groups:
        parts = [strip_radio_from_line(l, text_x_ref) for l in grp]
        joined = clean_spaces(" ".join(p for p in parts if p))
        joined = RADIO_PREFIX_RE.sub("", joined).strip()
        joined = re.sub(r"^[A-D][\.\,]\s+", "", joined).strip()
        if joined and not is_noise_line(joined):
            out.append(joined)
    return out


def parse_at17() -> list[dict]:
    pdf_path = DE_THI_DIR / "Trắc nghiệm cuối kỳ AT17.pdf"
    tasks = [
        (pdf_path, p, 280, False, False, 0.04 if p in (38, 39, 40, 41) else 0.0)
        for p in range(45)
    ]
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
        pages = list(ex.map(ocr_pdf_page_tsv, tasks))
    pages.sort(key=lambda x: x[0])

    q_start_re = re.compile(r"^(?:.{0,3}\s+)?(\d{1,2})\.+\s*(.+)$")
    diem_re = re.compile(r"(?:\[?[LlI134]{1,3})?\(?\s*\d+\s*[Đđ]i[ểe]m\s*\).*$", re.I)

    def extract_from_page(pno: int, raw_lines: list[dict]) -> list[dict]:
        lines = [l for l in raw_lines if not is_noise_line(l["text"])]
        starts = [i for i, l in enumerate(lines) if q_start_re.match(l["text"])]
        out: list[dict] = []
        for s_idx, start_i in enumerate(starts):
            end_i = starts[s_idx + 1] if s_idx + 1 < len(starts) else len(lines)
            block = lines[start_i:end_i]
            m = q_start_re.match(block[0]["text"])
            q_num = int(m.group(1))
            if pno == 17 and q_num == 7:
                q_num = 17

            diem_idx = None
            for k, l in enumerate(block):
                if re.search(r"\(?\s*\d+\s*[Đđ]i[ểe]m\s*\)", l["text"], re.I):
                    diem_idx = k
                    break
            if diem_idx is None:
                diem_idx = 0
                for k, l in enumerate(block[:3]):
                    if l["text"].rstrip().endswith(("?", ":")):
                        diem_idx = k
                        break

            stem_lines = block[: diem_idx + 1]
            stem_texts = [q_start_re.match(stem_lines[0]["text"]).group(2)] + [l["text"] for l in stem_lines[1:]]
            stem = diem_re.sub("", " ".join(stem_texts))
            stem = clean_spaces(stem)

            opt_lines = block[diem_idx + 1 :]
            opts_text = split_options_by_gap_or_label(opt_lines)
            if len(opts_text) == 4 and len(stem) >= 12:
                out.append(
                    {
                        "source": "at17",
                        "page": pno,
                        "number": q_num,
                        "stem": stem,
                        "options": [{"label": lbl, "text": txt} for lbl, txt in zip(["A", "B", "C", "D"], opts_text)],
                        "source_marked_answer": None,
                        "needs_repair": False,
                    }
                )
        return out

    parsed: list[dict] = []
    for pno, raw_lines in pages:
        res = extract_from_page(pno, raw_lines)
        if not res:
            # Fallback retry at 250 DPI + psm 6 for moire pages like p5
            img = prep_pdf_page_img(pdf_path, pno - 1, dpi=250, autocontrast=False, deskew=False, crop_left_ratio=0.04 if pno in (39, 40, 41, 42) else 0.0)
            words = run_tesseract_tsv(img, psm="6")
            retry_lines = group_words_to_lines(words, y_tol=22.0)
            res = extract_from_page(pno, retry_lines)
        parsed.extend(res)

    return dedup_questions(parsed, "at17")


def parse_ct8() -> list[dict]:
    pdf_path = DE_THI_DIR / "Giua ki CT8.pdf"
    tasks = [(pdf_path, p, 300, True, True, 0.0) for p in range(45)]
    with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
        pages = list(ex.map(ocr_pdf_page_tsv, tasks))
    pages.sort(key=lambda x: x[0])

    q_start_re = re.compile(r"^C[aâăầảãạấầẩẫậ]u\s+(\d+)\s*[:.]\s*(.*)$", re.I)

    parsed: list[dict] = []
    for pno, raw_lines in pages:
        if pno == 31:
            continue
        lines = [l for l in raw_lines if not is_noise_line(l["text"])]
        starts = [i for i, l in enumerate(lines) if q_start_re.match(l["text"])]
        for s_idx, start_i in enumerate(starts):
            end_i = starts[s_idx + 1] if s_idx + 1 < len(starts) else len(lines)
            block = lines[start_i:end_i]
            m = q_start_re.match(block[0]["text"])
            q_num = int(m.group(1))

            # Estimate normal line height in block
            med_h = float(np.median([max(12, l["bottom"] - l["top"]) for l in block]))

            # Find stem_end using vertical gap to first option OR explicit A. option
            stem_end = 0
            for k in range(len(block) - 1):
                cur_txt = block[k]["text"].rstrip()
                next_txt = block[k + 1]["text"]
                gap = block[k + 1]["top"] - block[k]["bottom"]
                # Explicit A. option on next line
                if re.match(r"^(?:[\W_CcOo0@®©\(\)\]]{0,5}\s*)?A[\.\,]\s+\S", next_txt):
                    stem_end = k
                    break
                # Large vertical gap between stem and first option (typical Google Forms gap >= 0.9 * med_h)
                if gap >= med_h * 0.9:
                    stem_end = k
                    break
                # Punctuation ending stem with moderate gap
                if cur_txt.endswith(("?", ":")) and gap >= med_h * 0.45 and k < 4:
                    stem_end = k
                    break
                stem_end = k + 1

            stem_lines = block[: stem_end + 1]
            first_part = m.group(2).strip()
            stem_texts = ([first_part] if first_part else []) + [l["text"] for l in stem_lines[1:]]
            stem = clean_spaces(" ".join(stem_texts))

            opt_lines = block[stem_end + 1 :]
            opts_text = split_options_by_gap_or_label(opt_lines)
            if len(opts_text) == 4 and len(stem) >= 12:
                parsed.append(
                    {
                        "source": "ct8",
                        "page": pno,
                        "number": q_num,
                        "stem": stem,
                        "options": [{"label": lbl, "text": txt} for lbl, txt in zip(["A", "B", "C", "D"], opts_text)],
                        "source_marked_answer": None,
                        "needs_repair": False,
                    }
                )

    return dedup_questions(parsed, "ct8")


def ocr_kthp_image(fname: str) -> tuple[str, list[dict]]:
    img = Image.open(DE_THI_DIR / "Đề khác" / fname).convert("L")
    w, h = img.size
    top_ratio = 0.005 if fname.startswith("177118346") else 0.03
    bot_ratio = 0.96 if fname.startswith("177118346") else 0.95
    img = img.crop((0, int(h * top_ratio), w, int(h * bot_ratio)))
    img = img.resize((img.width * 2, img.height * 2), Image.Resampling.BICUBIC)
    arr = np.asarray(img, dtype=np.float32)
    lo, hi = np.percentile(arr, (2, 98))
    arr = np.clip((arr - lo) * 255.0 / max(1.0, hi - lo), 0, 255).astype(np.uint8)
    pil_img = Image.fromarray(arr)
    ang = estimate_skew(arr, max_deg=3.0)
    if abs(ang) >= 0.2:
        pil_img = pil_img.rotate(ang, resample=Image.Resampling.BICUBIC, fillcolor=255)
    words = run_tesseract_tsv(pil_img, psm="4")
    lines = group_words_to_lines(words, y_tol=18.0 if fname.startswith("177118346") else 16.0)
    return (fname, lines)


def parse_kthp() -> list[dict]:
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as ex:
        img_lines = list(ex.map(ocr_kthp_image, KTHP_IMAGE_FILES))

    q_hdr_re = re.compile(
        r"^(?:[\W_]{0,3}\s*)?(?:C[Gcs]?[aâăầẩảãạấầẩẫậ]u(?:\s+[aâ]u)?|[sz][aâ]u|[aâ]u|3u|i?U)\s*(\d{1,2})\s*[\.:,]+\s*(.*)$",
        re.I,
    )
    opt_re = re.compile(
        r"^[\(\{\[\|IÍ]*([A-Da-d8G0]{1,2})[\)\}\]\s]*[O0©®@•●\.\,]*\s*(.+)$"
    )

    def map_opt_lbl(raw: str) -> str | None:
        r = raw.upper()
        m = {
            "A": "A", "B": "B", "8": "B", "8B": "B", "B8": "B",
            "C": "C", "G": "C", "G0": "C", "E9": "C",
            "D": "D", "0": "D", "0D": "D", "D0": "D", "ID": "D",
        }
        return m.get(r)

    by_num: dict[int, dict] = {}
    for fname, lines in img_lines:
        lines = [l for l in lines if not is_noise_line(l["text"])]
        cur_num: int | None = None
        cur_stem: list[str] = []
        cur_opts: dict[str, str] = {}
        last_lbl: str | None = None
        seen_in_file: set[int] = set()

        def flush():
            if cur_num is None:
                return
            rec = by_num.setdefault(cur_num, {"stem": "", "options": {}, "files": []})
            stem_str = clean_spaces(" ".join(cur_stem))
            if len(stem_str) > len(rec["stem"]):
                rec["stem"] = stem_str
            for k, v in cur_opts.items():
                v_clean = clean_spaces(v)
                if len(v_clean) > len(rec["options"].get(k, "")):
                    rec["options"][k] = v_clean
            rec["files"].append(fname)

        for idx, l in enumerate(lines):
            txt = l["text"].strip()
            if cur_num is None and idx == 0 and txt.startswith("Đại hội IV của Đảng"):
                cur_num = 1
                cur_stem = [txt]
                cur_opts = {}
                last_lbl = None
                seen_in_file.add(1)
                continue
            if cur_num is None and idx == 0 and "Trong" in txt and "Cương lĩnh" in txt:
                cur_num = 31
                cur_stem = [txt]
                cur_opts = {}
                last_lbl = None
                seen_in_file.add(31)
                continue
            if cur_num is None and idx == 0 and "Hội nghị" in txt and "18" in txt:
                cur_num = 44
                cur_stem = [txt]
                cur_opts = {}
                last_lbl = None
                seen_in_file.add(44)
                continue
            if cur_num == 32 and "Ba chương trình kinh" in txt:
                flush()
                cur_num = 33
                cur_stem = [txt]
                cur_opts = {}
                last_lbl = None
                seen_in_file.add(33)
                continue
            if cur_num == 48 and "Phương hướng" in txt:
                flush()
                cur_num = 49
                cur_stem = [txt]
                cur_opts = {}
                last_lbl = None
                seen_in_file.add(49)
                continue

            m_q = q_hdr_re.match(txt)
            if m_q:
                flush()
                num = int(m_q.group(1))
                if num == 36 and "Đại hội X (2006)" in m_q.group(2) and 35 not in seen_in_file:
                    num = 35
                seen_in_file.add(num)
                cur_num = num
                rest = re.sub(r"^\d{1,2}\.\s*", "", m_q.group(2).strip())
                cur_stem = [rest] if rest else []
                cur_opts = {}
                last_lbl = None
                continue

            if cur_num == 1 and ("Coi phát triển" in txt or "Goi phát triển" in txt):
                cur_opts.setdefault("A", re.sub(r"^[GC]oi\b", "Coi", txt))
                last_lbl = "A"
                continue
            if cur_num == 1 and re.match(r"^[GC]oi\s+trọng", txt):
                cur_opts.setdefault("B", re.sub(r"^[GC]oi\b", "Coi", txt))
                last_lbl = "B"
                continue
            if cur_num == 44 and txt.startswith("Đánh mạnh về"):
                nxt = {"A": "B", "B": "C", "C": "D"}.get(last_lbl, "A")
                cur_opts.setdefault(nxt, txt)
                last_lbl = nxt
                continue

            m_o = opt_re.match(txt)
            if m_o and re.match(r"^[\(\{\[\|IÍ]*[A-Da-d8G0]{1,2}[\)\}\]]", txt):
                lbl = map_opt_lbl(m_o.group(1))
                if lbl:
                    val = re.sub(r"^(?:[O0ØƠ©®@•●\.\,\s]+|C\s+|CO\s+)", "", m_o.group(2)).strip()
                    if cur_num is not None and lbl not in cur_opts:
                        cur_opts[lbl] = val
                        last_lbl = lbl
                    continue

            if cur_num == 35 and re.match(r"^go\s+[°•●]", txt):
                val = re.sub(r"^go\s+[°•●]\s*", "", txt).strip()
                cur_opts.setdefault("C", val)
                last_lbl = "C"
                continue

            if cur_num is not None:
                if last_lbl is None:
                    cur_stem.append(txt)
                else:
                    cur_opts[last_lbl] = (cur_opts[last_lbl] + " " + txt).strip()
        flush()

    parsed: list[dict] = []
    for num in sorted(by_num):
        rec = by_num[num]
        stem_clean = re.sub(r"^C[aâăầẩ]u\s+\d+\.\s*", "", rec["stem"], flags=re.I).strip()
        if all(lbl in rec["options"] and len(rec["options"][lbl]) >= 1 for lbl in ("A", "B", "C", "D")) and len(stem_clean) >= 12:
            parsed.append(
                {
                    "source": "kthp-2020-2021",
                    "number": num,
                    "stem": stem_clean,
                    "options": [{"label": lbl, "text": rec["options"][lbl]} for lbl in ("A", "B", "C", "D")],
                    "source_marked_answer": None,
                    "needs_repair": False,
                }
            )
    return dedup_questions(parsed, "kthp-2020-2021")


def normalize_for_dedup(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)
    return re.sub(r"\s+", " ", text).strip()


def dedup_questions(questions: list[dict], source_id: str) -> list[dict]:
    kept: list[dict] = []
    seen_norms: list[str] = []
    for q in questions:
        s_norm = normalize_for_dedup(q["stem"])
        is_dup = False
        for idx, prev_norm in enumerate(seen_norms):
            if s_norm == prev_norm or difflib.SequenceMatcher(None, s_norm, prev_norm).ratio() >= 0.88:
                prev_len = len(kept[idx]["stem"]) + sum(len(o["text"]) for o in kept[idx]["options"])
                cur_len = len(q["stem"]) + sum(len(o["text"]) for o in q["options"])
                if cur_len > prev_len:
                    kept[idx] = q
                    seen_norms[idx] = s_norm
                is_dup = True
                break
        if not is_dup:
            kept.append(q)
            seen_norms.append(s_norm)
    kept.sort(key=lambda x: (x["number"], x.get("page", 0)))
    return kept


def build_at17_ct8_kthp() -> dict:
    t0 = time.time()
    at17_qs = parse_at17()
    print(f"[at17] Parsed & deduplicated {len(at17_qs)} questions")
    ct8_qs = parse_ct8()
    print(f"[ct8] Parsed & deduplicated {len(ct8_qs)} questions")
    kthp_qs = parse_kthp()
    print(f"[kthp-2020-2021] Parsed & deduplicated {len(kthp_qs)} questions")

    payload = {
        "note": (
            "Số hóa bằng Tesseract 5.4 (vie) đa luồng từ PDF/ảnh đề thi. "
            "Tuyệt đối không lấy radio button thí sinh tích (source_marked_answer = null). "
            "Đã khử trùng lặp nội bộ từng đề."
        ),
        "total_questions": len(at17_qs) + len(ct8_qs) + len(kthp_qs),
        "sources": {
            "at17": {
                "source": "at17",
                "source_file": "Đề thi/Trắc nghiệm cuối kỳ AT17.pdf",
                "exam_title": "Trắc nghiệm cuối kỳ môn Lịch sử Đảng - AT17",
                "total_questions": len(at17_qs),
                "questions": at17_qs,
            },
            "ct8": {
                "source": "ct8",
                "source_file": "Đề thi/Giua ki CT8.pdf",
                "exam_title": "Kiểm tra giữa kỳ môn Lịch sử Đảng - CT8",
                "total_questions": len(ct8_qs),
                "questions": ct8_qs,
            },
            "kthp-2020-2021": {
                "source": "kthp-2020-2021",
                "source_files": [f"Đề thi/Đề khác/{f}" for f in KTHP_IMAGE_FILES],
                "exam_title": "Thi KTHP 2020-2021 (Đề khác)",
                "total_questions": len(kthp_qs),
                "questions": kthp_qs,
            },
        },
    }
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    AT17_CT8_KTHP_JSON.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[at17_ct8_kthp] Saved total {payload['total_questions']} questions in {time.time() - t0:.1f}s -> {AT17_CT8_KTHP_JSON}")
    return payload


def main() -> None:
    build_thay_cuong()
    build_at17_ct8_kthp()


if __name__ == "__main__":
    main()
