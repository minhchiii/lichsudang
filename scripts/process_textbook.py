#!/usr/bin/env python3
"""
Split 2-up 2021 Vietnamese Communist Party History textbook PDF into 429 WebP pages
plus p216_essays.webp, run Vietnamese Tesseract OCR with checkpointing, and
extract PDF p.216 essay prompts into data/raw/pdf_p216_essays.json.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import os
import re
import subprocess
import sys
import tempfile
import time
from pathlib import Path

import numpy as np
import pymupdf
from PIL import Image

PDF_PATH = Path(
    r"C:\Users\OS\.gemini\antigravity\brain\1356940f-7948-4584-a7ca-5ab8849ff99f"
    r"\scratch\lsd_extracted\lịch sử đảng cộng sản việt nam"
    r"\673450268-Giao-trinh-Lịch-sử-Đảng-Cộng-sản-Việt-Nam-2021.pdf"
)
PROJECT_ROOT = Path(r"C:\Users\OS\.gemini\antigravity\scratch\on-thi-lich-su-dang")
WEBP_DIR = PROJECT_ROOT / "public" / "textbook_pages"
RAW_DIR = PROJECT_ROOT / "data" / "raw"
TEXTBOOK_JSON = RAW_DIR / "textbook_pages.json"
P216_JSON = RAW_DIR / "pdf_p216_essays.json"

TESSERACT_EXE = Path(r"C:\Program Files\Tesseract-OCR\tesseract.exe")
TESSDATA_DIR = Path(
    r"C:\Users\OS\.gemini\antigravity\brain\200b5f4f-7360-48e5-8943-e9418cfe9021"
    r"\scratch\tessdata"
)

WATERMARK_PATTERNS = [
    re.compile(r"photokhoahoc\s*[@a-z0-9.\-_]*", re.IGNORECASE),
    re.compile(r"gmail\.c[oö0][mnr]?", re.IGNORECASE),
    re.compile(r"zalo\s*[:;\-]?\s*0?912[\s.\-]*447[\s.\-]*854", re.IGNORECASE),
    re.compile(r"[-–—]\s*zalo\s*[:;\-]?\s*[0-9\s]{5,}", re.IGNORECASE),
    re.compile(r"0912\s*447\s*854", re.IGNORECASE),
]


def get_chapter(printed_page: int) -> int:
    if printed_page <= 34:
        return 0
    if printed_page <= 126:
        return 1
    if printed_page <= 236:
        return 2
    if printed_page <= 408:
        return 3
    return 4


def build_page_specs() -> list[dict]:
    specs: list[dict] = [
        {
            "printed_page": 11,
            "pdf_page": 1,
            "pdf_index": 0,
            "side": "right",
            "chapter": get_chapter(11),
            "image_path": "/textbook_pages/p011.webp",
            "webp_file": str(WEBP_DIR / "p011.webp"),
        }
    ]
    for pdf_page in range(2, 216):
        pdf_index = pdf_page - 1
        left_page = 2 * pdf_page + 8
        right_page = 2 * pdf_page + 9
        specs.append(
            {
                "printed_page": left_page,
                "pdf_page": pdf_page,
                "pdf_index": pdf_index,
                "side": "left",
                "chapter": get_chapter(left_page),
                "image_path": f"/textbook_pages/p{left_page:03d}.webp",
                "webp_file": str(WEBP_DIR / f"p{left_page:03d}.webp"),
            }
        )
        specs.append(
            {
                "printed_page": right_page,
                "pdf_page": pdf_page,
                "pdf_index": pdf_index,
                "side": "right",
                "chapter": get_chapter(right_page),
                "image_path": f"/textbook_pages/p{right_page:03d}.webp",
                "webp_file": str(WEBP_DIR / f"p{right_page:03d}.webp"),
            }
        )
    return specs


def clean_ocr_text(raw: str) -> str:
    lines: list[str] = []
    for line in raw.splitlines():
        cleaned = line
        for pat in WATERMARK_PATTERNS:
            cleaned = pat.sub("", cleaned)
        cleaned = re.sub(r"\s{2,}", " ", cleaned).strip()
        # Skip lines that only had watermark remnants like "@" or "-" or "."
        if re.fullmatch(r"[@\-–—_.,:;|]+", cleaned):
            cleaned = ""
        lines.append(cleaned)
    text = "\n".join(lines)
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    return text


def render_webp_pages(specs: list[dict], force: bool = False) -> None:
    WEBP_DIR.mkdir(parents=True, exist_ok=True)
    doc = pymupdf.open(PDF_PATH)
    rendered = 0
    for spec in specs:
        out_file = Path(spec["webp_file"])
        if out_file.exists() and not force:
            continue
        page = doc[spec["pdf_index"]]
        r = page.rect
        clip = (
            pymupdf.Rect(0, 0, r.width / 2, r.height)
            if spec["side"] == "left"
            else pymupdf.Rect(r.width / 2, 0, r.width, r.height)
        )
        pix = page.get_pixmap(dpi=150, clip=clip)
        img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
        img.save(out_file, "WEBP", quality=78)
        rendered += 1

    p216_webp = WEBP_DIR / "p216_essays.webp"
    if not p216_webp.exists() or force:
        pix216 = doc[215].get_pixmap(dpi=200)
        img216 = Image.frombytes("RGB", [pix216.width, pix216.height], pix216.samples)
        img216.save(p216_webp, "WEBP", quality=85)
        rendered += 1

    doc.close()
    print(f"[webp] Rendered {rendered} missing/forced WebP files (total specs: {len(specs)} + p216_essays).")


def ocr_single_page(spec: dict) -> tuple[int, str]:
    """Render one half-page at 250 DPI grayscale with 12pt gutter trim and run Tesseract."""
    doc = pymupdf.open(PDF_PATH)
    page = doc[spec["pdf_index"]]
    r = page.rect
    if spec["side"] == "left":
        clip = pymupdf.Rect(0, 0, r.width / 2 - 12, r.height)
    else:
        # For PDF p.1 (cover/intro page 11), 12pt gutter trim on left is also safe
        clip = pymupdf.Rect(r.width / 2 + 12, 0, r.width, r.height)
    pix = page.get_pixmap(dpi=250, clip=clip, colorspace=pymupdf.csGRAY)
    doc.close()

    img = Image.frombytes("L", [pix.width, pix.height], pix.samples)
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
                "3",
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            env=env,
            check=False,
        )
        cleaned = clean_ocr_text(proc.stdout)
        return spec["printed_page"], cleaned
    finally:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)


def run_textbook_ocr(specs: list[dict], workers: int = 12, batch_size: int = 24) -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    existing: dict[int, dict] = {}
    if TEXTBOOK_JSON.exists():
        try:
            loaded = json.loads(TEXTBOOK_JSON.read_text(encoding="utf-8"))
            for item in loaded:
                if item.get("text"):
                    existing[int(item["printed_page"])] = item
        except Exception:
            pass

    pending = [s for s in specs if s["printed_page"] not in existing]
    print(f"[ocr] Already cached: {len(existing)}, pending: {len(pending)}")

    if pending:
        t0 = time.time()
        with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as ex:
            for start in range(0, len(pending), batch_size):
                chunk = pending[start : start + batch_size]
                futures = {ex.submit(ocr_single_page, s): s for s in chunk}
                for fut in concurrent.futures.as_completed(futures):
                    spec = futures[fut]
                    pnum, text = fut.result()
                    existing[pnum] = {
                        "printed_page": pnum,
                        "pdf_page": spec["pdf_page"],
                        "side": spec["side"],
                        "chapter": spec["chapter"],
                        "image_path": spec["image_path"],
                        "text": text,
                    }
                # Checkpoint save
                ordered = [existing[s["printed_page"]] for s in specs if s["printed_page"] in existing]
                TEXTBOOK_JSON.write_text(
                    json.dumps(ordered, ensure_ascii=False, indent=2),
                    encoding="utf-8",
                )
                done_cnt = len(ordered)
                elapsed = time.time() - t0
                print(
                    f"[ocr] Checkpoint saved: {done_cnt}/{len(specs)} pages "
                    f"({elapsed:.1f}s elapsed)"
                )

    ordered = [existing[s["printed_page"]] for s in specs]
    TEXTBOOK_JSON.write_text(
        json.dumps(ordered, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"[ocr] Completed all {len(ordered)} pages -> {TEXTBOOK_JSON}")


def ocr_p216_essays() -> None:
    """OCR PDF page 216 (two columns) into structured raw JSON."""
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    doc = pymupdf.open(PDF_PATH)
    page = doc[215]
    r = page.rect
    col_texts: list[str] = []
    for clip in [
        pymupdf.Rect(0, 0, r.width * 0.50, r.height),
        pymupdf.Rect(r.width * 0.50, 0, r.width, r.height),
    ]:
        pix = page.get_pixmap(dpi=250, clip=clip, colorspace=pymupdf.csGRAY)
        img = Image.frombytes("L", [pix.width, pix.height], pix.samples)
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
                    "4",
                ],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                env=env,
                check=False,
            )
            col_texts.append(proc.stdout)
        finally:
            if os.path.exists(tmp_path):
                os.unlink(tmp_path)
    doc.close()

    full_text = "\n".join(col_texts)
    # Parse questions 1..6 from full_text
    # Split on lines starting with "<num>."
    lines = [ln.strip() for ln in full_text.splitlines() if ln.strip()]
    questions: list[dict] = []
    current: dict | None = None
    q_pat = re.compile(r"^([1-6])\.\s*(.+)$")
    header_title = "TỰ LUẬN MÔN LỊCH SỬ ĐẢNG CỘNG SẢN VIỆT NAM"

    for ln in lines:
        if "TỰ LUẬN MÔN" in ln.upper():
            continue
        m = q_pat.match(ln)
        if m:
            if current:
                questions.append(current)
            current = {
                "number": int(m.group(1)),
                "question": m.group(2).strip(),
                "raw_lines": [],
            }
        elif current is not None:
            current["raw_lines"].append(ln)
    if current:
        questions.append(current)

    for q in questions:
        # Rebuild paragraphs / bullets cleanly
        points: list[str] = []
        buf = ""
        for ln in q.pop("raw_lines"):
            if ln.startswith("-") or ln.endswith(":"):
                if buf:
                    points.append(buf.strip())
                    buf = ""
                if ln.startswith("-"):
                    buf = ln
                else:
                    points.append(ln)
            else:
                buf = f"{buf} {ln}".strip() if buf else ln
        if buf:
            points.append(buf.strip())
        q["suggested_points"] = points
        q["suggested_answer_text"] = "\n".join(points)

    # Fix known Tesseract Vietnamese diacritic glitches verified against p216_essays.png
    p216_fixes = [
        ("bên vững", "bền vững"),
        ("ven biên", "ven biển"),
        ("phố biến", "phổ biến"),
        ("môi trường biên.", "môi trường biển."),
        ("bảo vệ biền, đảo.", "bảo vệ biển, đảo."),
        ("đầu tranh", "đấu tranh"),
        ("tốt đề nâng", "tốt để nâng"),
        ("phần đầu trở", "phấn đấu trở"),
        ("đề tạo ra", "để tạo ra"),
        ("biến đồi khí hậu", "biến đổi khí hậu"),
        ("đi đâu trong", "đi đầu trong"),
        ("vần đề", "vấn đề"),
        ("đầy lùi", "đẩy lùi"),
        ("đây lùi", "đẩy lùi"),
        ("ghi dầu ấn", "ghi dấu ấn"),
        ("quốc tế. i", "quốc tế."),
        ("cụ thề", "cụ thể"),
        ("phát triển nhân đài, Nhân tài", "phát triển nhân tài. Nhân tài"),
        ("họ: được", "họ; được"),
        ("cống hiển", "cống hiến"),
        ("đồi mới chính sách", "đổi mới chính sách"),
        ("hiệu quá", "hiệu quả"),
        ("thăng tiền", "thăng tiến"),
        ("tô chức", "tổ chức"),
        ("nguồn lực đề phát triển", "nguồn lực để phát triển"),
        ("lồi sống", "lối sống"),
        ("găn với", "gắn với"),
        ("phòng, chồng", "phòng, chống"),
        ("phồ biến", "phổ biến"),
        ("đường lồi", "đường lối"),
        ("nhiệm đề xảy", "nhiệm để xảy"),
        ("mồi quan tâm", "mối quan tâm"),
        ("ồn định", "ổn định"),
        ("các ôn lý luận", "các môn lý luận"),
        ("cho thầy,", "cho thấy,"),
        ("yêu cầu đồi mới", "yêu cầu đổi mới"),
        ("giảng đạy", "giảng dạy"),
        ("đề thi qua môn", "để thi qua môn"),
        ("học đồi phó", "học đối phó"),
        ("“học đề hành”", "“học để hành”"),
        ("các vân đề", "các vấn đề"),
        ("thấy \\ vấn đề", "thấy vấn đề"),
        ("triệt đề...", "triệt để..."),
        ("theo kiều", "theo kiểu"),
        ("sinh viên phái tự học", "sinh viên phải tự học"),
        ("tằm quan trọng", "tầm quan trọng"),
        ("Một sô sinh viên", "Một số sinh viên"),
        ("nhiều l trường", "nhiều trường"),
        ("không giông nhau", "không giống nhau"),
        ("thiểu giảng đường", "thiếu giảng đường"),
        ("xếp đầy.", "xếp đấy."),
        ("kiểu á áp đặt", "kiểu áp đặt"),
        ("lý thuyết chung:", "lý thuyết chung;"),
        ("vấn đề đề lôi cuốn", "vấn đề để lôi cuốn"),
        ("cuồn hút", "cuốn hút"),
        ("nhóm có định và không có định", "nhóm cố định và không cố định"),
        ("tiền trình", "tiến trình"),
        ("mình đề cùng", "mình để cùng"),
        ("ra... đề lại ấn tượng", "ra... để lại ấn tượng"),
        ("tiềm thức sinh viên giảng viên", "tiềm thức sinh viên, giảng viên"),
        ("căng thắng", "căng thẳng"),
        ("sau môi bài học", "sau mỗi bài học"),
        ("bản thân đề phân tích", "bản thân để phân tích"),
        ("Đề lý luận", "Để lý luận"),
        ("liên quan đề gắn kết", "liên quan để gắn kết"),
    ]

    def apply_fixes(s: str) -> str:
        for old, new in p216_fixes:
            s = s.replace(old, new)
        return s

    for q in questions:
        q["question"] = apply_fixes(q["question"])
        if q["number"] == 5:
            txt = apply_fixes(q["suggested_answer_text"])
            for sp in [
                "Do thiếu kinh nghiệm và vốn sống",
                "Với thời lượng học trên lớp ít",
                "Về phía sinh viên,",
                "Một số sinh viên trả lời",
                "Bên cạnh đó, việc sắp xếp",
            ]:
                txt = txt.replace(" " + sp, "\n" + sp)
            txt = txt.replace("Chủ tịch Hồ Chí Minh\n", "Chủ tịch Hồ Chí Minh.\n")
            txt = txt.replace("là một điều khó\n", "là một điều khó.\n")
            txt = txt.replace("thực tiễn của mình\n", "thực tiễn của mình.\n")
            pts = [p.strip() for p in txt.splitlines() if p.strip()]
            q["suggested_points"] = pts
            q["suggested_answer_text"] = "\n".join(pts)
        else:
            q["suggested_points"] = [apply_fixes(p) for p in q["suggested_points"]]
            q["suggested_answer_text"] = "\n".join(q["suggested_points"])

    payload = {
        "source": "673450268-Giao-trinh-Lịch-sử-Đảng-Cộng-sản-Việt-Nam-2021.pdf",
        "pdf_page": 216,
        "image_path": "/textbook_pages/p216_essays.webp",
        "title": header_title,
        "count": len(questions),
        "essays": questions,
    }
    P216_JSON.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[p216] Extracted {len(questions)} essays -> {P216_JSON}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--force-webp", action="store_true")
    parser.add_argument("--skip-ocr", action="store_true")
    parser.add_argument("--p216-only", action="store_true")
    parser.add_argument("--workers", type=int, default=12)
    args = parser.parse_args()

    specs = build_page_specs()
    if args.p216_only:
        ocr_p216_essays()
        return 0

    render_webp_pages(specs, force=args.force_webp)
    ocr_p216_essays()
    if not args.skip_ocr:
        run_textbook_ocr(specs, workers=args.workers)
    return 0


if __name__ == "__main__":
    sys.exit(main())
