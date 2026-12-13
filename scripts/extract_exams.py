"""Extract exam questions and essays from source .docx files and render exam PDFs."""

import json
import os
import re
import unicodedata
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

SOURCE_DIR = Path(
    r"C:\Users\OS\.gemini\antigravity\brain\1356940f-7948-4584-a7ca-5ab8849ff99f\scratch\lsd_extracted\lịch sử đảng cộng sản việt nam"
)
PROJECT_DIR = Path(r"C:\Users\OS\.gemini\antigravity\scratch\on-thi-lich-su-dang")
RAW_DIR = PROJECT_DIR / "data" / "raw"
SCRATCH_RENDER_DIR = Path(
    r"C:\Users\OS\.gemini\antigravity\brain\a72d7d6c-10d7-4351-8ba6-e77cdbaf64ca\scratch\rendered_pdfs"
)

NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}


def norm(text: str) -> str:
    return unicodedata.normalize("NFC", text)


def read_docx_paragraphs(docx_path: Path) -> list[tuple[str, object]]:
    """Read body paragraphs and tables from a .docx XML, preserving tabs as '\\t'."""
    with zipfile.ZipFile(docx_path) as z:
        root = ET.fromstring(z.read("word/document.xml"))
    body = root.find("w:body", NS)
    items: list[tuple[str, object]] = []
    for child in body:
        tag = child.tag.split("}")[-1]
        if tag == "p":
            parts: list[str] = []
            for elem in child.iter():
                t = elem.tag.split("}")[-1]
                if t == "t" and elem.text:
                    parts.append(elem.text)
                elif t in ("tab", "ptab"):
                    parts.append("\t")
                elif t == "br":
                    parts.append("\n")
            txt = norm("".join(parts))
            if txt.strip():
                items.append(("p", txt))
        elif tag == "tbl":
            rows: list[list[str]] = []
            for tr in child.findall("./w:tr", NS):
                row: list[str] = []
                for tc in tr.findall("./w:tc", NS):
                    ps: list[str] = []
                    for p in tc.findall(".//w:p", NS):
                        p_parts = []
                        for elem in p.iter():
                            t = elem.tag.split("}")[-1]
                            if t == "t" and elem.text:
                                p_parts.append(elem.text)
                            elif t in ("tab", "ptab"):
                                p_parts.append(" ")
                            elif t == "br":
                                p_parts.append("\n")
                        p_txt = norm("".join(p_parts)).strip()
                        if p_txt:
                            ps.append(p_txt)
                    row.append("\n".join(ps))
                rows.append(row)
            items.append(("tbl", rows))
    return items


OCR_GARBAGE_PATTERNS = [
    (r"\b1\s+9\s+\d\s+\d\b", "spaced_year_ocr"),
    (r"\b1\s+9\s+\d{2}\b", "spaced_year_ocr"),
    (r"\b4 sản\b", "ocr_4_san"),
    (r"chống nạn môi trường", "ocr_nan_moi_truong"),
    (r"cho bé hình thức", "ocr_cho_be_hinh_thuc"),
    (r"bắn kiến now", "ocr_ban_kien_now"),
    (r"nă ương", "ocr_na_uong"),
    (r"và hàn\b", "ocr_va_han"),
    (r"c…+", "ocr_ellipsis_missing"),
    (r"chủ t\b", "truncated_chu_t"),
    (r"thoả\s*$", "truncated_option_text"),
    (r"Đông Nam A\b", "ocr_dong_nam_a"),
    (r"Phải viên", "ocr_phai_vien"),
    (r"thờỉ|gỉành|mỉền", "ocr_diacritic_typo"),
    (r"hường\b|đồi mới|phần đầu|dây mạnh", "ocr_typo"),
    (r"bước ngoặc|quý báo", "typo_spelling"),
    (r"đại biểu.*lần thứ.*\?\s*$", "normal"),
]


def detect_repair_reasons(q_num: int, stem: str, options: list[dict], marked: str | None) -> list[str]:
    reasons: list[str] = []
    labels = [o["label"] for o in options]
    if len(options) != 4:
        reasons.append(f"option_count_{len(options)}")
    if labels != ["A", "B", "C", "D"]:
        reasons.append(f"labels_{','.join(labels)}")
    if marked not in ("A", "B", "C", "D"):
        reasons.append("missing_marked_answer")

    combined = stem + "\n" + "\n".join(o["text"] for o in options)
    for pat, tag in OCR_GARBAGE_PATTERNS:
        if tag == "normal":
            continue
        if re.search(pat, combined, flags=re.IGNORECASE):
            if tag not in reasons:
                reasons.append(tag)

    # Short/truncated option check
    for o in options:
        if len(o["text"].strip()) <= 1 and not re.match(r"^\d+$", o["text"].strip()):
            reasons.append(f"very_short_option_{o['label']}")
        if o["text"].strip().endswith(("thoả", "Phal", "chủ t")):
            reasons.append(f"truncated_option_{o['label']}")

    # Specific known OCR/truncation defects from inspection
    if re.search(r"\b[Cc]ác\s+đại\s+hội|\b[Nn]gày\b", combined) and "…" in combined:
        if "ellipsis_missing" not in reasons:
            reasons.append("ellipsis_missing")
    if re.search(r"đại\s+biểu\s+nào|nghĩa\s+là\s+gì\s*\?\s*$", stem) is None and len(stem.strip()) < 15:
        reasons.append("short_stem")
    return sorted(set(reasons))


def parse_docx_trac_nghiem() -> dict:
    docx_path = SOURCE_DIR / "Tài liệu" / "Trắc nghiệm_.docx"
    items = read_docx_paragraphs(docx_path)
    raw_lines = [val for kind, val in items if kind == "p"]

    # Step 1: Fix the Câu 48 / Câu 50 splice directly at paragraph stream level
    fixed_lines: list[str] = []
    i = 0
    while i < len(raw_lines):
        line = raw_lines[i]
        if line.startswith("Câu 48.") and "chiến dịch ĐiệnVới chiến thắng" in line:
            # Split out Câu 50 (Đồng Khởi) + its options, and rejoin Câu 48
            part_48_head, part_50_q = line.split("Với chiến thắng", 1)
            part_50_q = "Với chiến thắng" + part_50_q
            # Next 2 lines are Đồng Khởi options, followed by " Biên Phủ (1954)..."
            opt_50_1 = raw_lines[i + 1]
            opt_50_2 = raw_lines[i + 2]
            part_48_tail = raw_lines[i + 3]
            fixed_lines.append(part_48_head.strip() + " " + part_48_tail.strip())
            # Collect Câu 48 options until Câu 49
            j = i + 4
            while j < len(raw_lines) and not raw_lines[j].lstrip().startswith("Câu 49."):
                fixed_lines.append(raw_lines[j])
                j += 1
            # Add Câu 49 and its options until "Câu 50. Câu 51."
            while j < len(raw_lines) and not raw_lines[j].lstrip().startswith("Câu 50."):
                fixed_lines.append(raw_lines[j])
                j += 1
            # Now insert reconstructed Câu 50 before Câu 51
            fixed_lines.append(f"Câu 50. {part_50_q.strip()}")
            fixed_lines.append(opt_50_1)
            fixed_lines.append(opt_50_2)
            # Strip "Câu 50. " prefix from the "Câu 50. Câu 51..." line
            if j < len(raw_lines):
                rem = re.sub(r"^Câu\s+50\.\s*", "", raw_lines[j].lstrip())
                fixed_lines.append(rem)
                i = j + 1
            else:
                i = j
            continue
        fixed_lines.append(line)
        i += 1

    # Step 2: Split lines that contain inline "Câu <N>." after previous option text
    split_lines: list[str] = []
    for line in fixed_lines:
        # Insert newline before any non-initial "Câu <num>."
        # Care: some questions mention something else? No, "Câu \d+\." with capital C is always question header in this doc.
        parts = re.split(r"(?<!^)\s*(?=\bCâu\s+\d+\.)", line)
        for p in parts:
            p_s = p.strip()
            if p_s:
                split_lines.append(p_s)

    # Step 3: Group lines into questions by "Câu <N>."
    questions_raw: list[tuple[int, list[str]]] = []
    cur_num: int | None = None
    cur_buf: list[str] = []
    for line in split_lines:
        m = re.match(r"^Câu\s+(\d+)\.\s*(.*)$", line, flags=re.DOTALL)
        if m:
            if cur_num is not None:
                questions_raw.append((cur_num, cur_buf))
            cur_num = int(m.group(1))
            rest = m.group(2).strip()
            cur_buf = [rest] if rest else []
        else:
            if cur_num is not None:
                cur_buf.append(line)
    if cur_num is not None:
        questions_raw.append((cur_num, cur_buf))

    # Step 4: Parse stem + options from each question's lines
    # Note: tabs were preserved inside lines; split by tab OR inline option boundary
    opt_start_re = re.compile(r"^\s*(\*\s*)?([A-D])\.\s*(.*)$", flags=re.DOTALL)
    # Inline option split when multiple options are separated by \t or multiple spaces (like "*A. Nguyễn Thái Học   B. Phan Bội Châu")
    inline_opt_split_re = re.compile(r"(?:\t+|\s{2,})(?=(?:\*\s*)?[A-D]\.)")

    parsed_questions: list[dict] = []
    for q_num, buf in questions_raw:
        # Expand tabs and inline option breaks
        tokens: list[str] = []
        for line in buf:
            # First split by tabs
            for seg in line.split("\t"):
                seg = seg.strip()
                if not seg:
                    continue
                # Also split if multiple spaces precede an option label like "   B."
                sub_segs = inline_opt_split_re.split(seg)
                for ss in sub_segs:
                    ss = ss.strip()
                    if ss:
                        tokens.append(ss)

        stem_parts: list[str] = []
        options: list[dict] = []
        marked_answer: str | None = None
        seen_first_opt = False

        for tok in tokens:
            m = opt_start_re.match(tok)
            if m:
                seen_first_opt = True
                has_star = bool(m.group(1))
                label = m.group(2)
                opt_text = re.sub(r"\s+", " ", m.group(3)).strip()
                if has_star:
                    marked_answer = label
                options.append({
                    "label": label,
                    "text": opt_text,
                    "is_starred": has_star,
                })
            else:
                if not seen_first_opt:
                    stem_parts.append(tok)
                else:
                    # Continuation of previous option (rare multiline option)
                    if options:
                        options[-1]["text"] = (options[-1]["text"] + " " + tok).strip()

        stem = re.sub(r"\s+", " ", " ".join(stem_parts)).strip()
        repair_reasons = detect_repair_reasons(q_num, stem, options, marked_answer)

        # Also check for specific known subtle OCR anomalies we want flagged
        q_obj = {
            "source": "docx_trac_nghiem",
            "source_file": "Tài liệu/Trắc nghiệm_.docx",
            "number": q_num,
            "stem": stem,
            "options": options,
            "source_marked_answer": marked_answer,
            "needs_repair": len(repair_reasons) > 0,
            "repair_reasons": repair_reasons,
        }
        if q_num in (48, 50):
            q_obj["restored_from_splice"] = True
        parsed_questions.append(q_obj)

    needs_repair_count = sum(1 for q in parsed_questions if q["needs_repair"])
    return {
        "source": "docx_trac_nghiem",
        "source_file": "Tài liệu/Trắc nghiệm_.docx",
        "total_questions": len(parsed_questions),
        "needs_repair_count": needs_repair_count,
        "questions": parsed_questions,
    }


def parse_essays() -> dict:
    # 1. Đề tự luận 2025 AT20.docx
    at20_path = SOURCE_DIR / "Đề thi" / "Cuối kỳ 2025 - AT20" / "Đề tự luận 2025 AT20.docx"
    at20_items = read_docx_paragraphs(at20_path)
    at20_text = "\n".join(val for kind, val in at20_items if kind == "p")
    at20_blocks = re.split(r"(?=\bĐề\s+\d+\s*:)", at20_text)
    at20_essays = []
    for blk in at20_blocks:
        blk = blk.strip()
        if not blk:
            continue
        m = re.match(r"^Đề\s+(\d+)\s*:\s*(.+)$", blk, flags=re.DOTALL)
        if m:
            at20_essays.append({
                "number": int(m.group(1)),
                "prompt": re.sub(r"\s+", " ", m.group(2)).strip(),
                "has_existing_answer": False,
                "existing_answer": None,
            })

    # 2. Tài liệu/Tự luận.docx
    tl_path = SOURCE_DIR / "Tài liệu" / "Tự luận.docx"
    tl_items = read_docx_paragraphs(tl_path)
    tl_essays = []
    cur_q = None
    cur_ans: list[str] = []
    for kind, val in tl_items:
        if kind != "p":
            continue
        m = re.match(r"^Câu\s+(\d+)\s*:\s*(.+)$", val, flags=re.DOTALL)
        if m:
            if cur_q is not None:
                ans_text = "\n".join(cur_ans).strip()
                cur_q["has_existing_answer"] = bool(ans_text)
                cur_q["existing_answer"] = ans_text if ans_text else None
                cur_q["is_partial_answer"] = cur_q["number"] in (1, 4)
                tl_essays.append(cur_q)
            cur_q = {
                "number": int(m.group(1)),
                "prompt": re.sub(r"\s+", " ", m.group(2)).strip(),
            }
            cur_ans = []
        else:
            if cur_q is not None:
                cur_ans.append(val.strip())
    if cur_q is not None:
        ans_text = "\n".join(cur_ans).strip()
        cur_q["has_existing_answer"] = bool(ans_text)
        cur_q["existing_answer"] = ans_text if ans_text else None
        cur_q["is_partial_answer"] = cur_q["number"] in (1, 4)
        tl_essays.append(cur_q)

    # 3. Tài liệu/Đề cương tự luận (cũ).docx (11 questions + 3 tables)
    dc_path = SOURCE_DIR / "Tài liệu" / "Đề cương tự luận (cũ).docx"
    dc_items = read_docx_paragraphs(dc_path)
    dc_essays = []
    dc_tables = []
    cur_dc = None
    cur_dc_lines: list[str] = []
    cur_dc_tbls: list[dict] = []

    for kind, val in dc_items:
        if kind == "p":
            m = re.match(r"^Câu\s+(\d+)\s*[:.]\s*(.+)$", val, flags=re.DOTALL)
            if m:
                if cur_dc is not None:
                    cur_dc["existing_outline"] = "\n".join(cur_dc_lines).strip()
                    cur_dc["tables"] = cur_dc_tbls
                    dc_essays.append(cur_dc)
                cur_dc = {
                    "number": int(m.group(1)),
                    "prompt": re.sub(r"\s+", " ", m.group(2)).strip(),
                }
                cur_dc_lines = []
                cur_dc_tbls = []
            elif cur_dc is not None:
                cur_dc_lines.append(val.strip())
        elif kind == "tbl":
            tbl_obj = {
                "table_index": len(dc_tables) + 1,
                "related_question_number": cur_dc["number"] if cur_dc else None,
                "row_count": len(val),
                "col_count": len(val[0]) if val else 0,
                "headers": val[0] if val else [],
                "rows": val[1:] if len(val) > 1 else [],
            }
            dc_tables.append(tbl_obj)
            if cur_dc is not None:
                cur_dc_tbls.append(tbl_obj)
    if cur_dc is not None:
        cur_dc["existing_outline"] = "\n".join(cur_dc_lines).strip()
        cur_dc["tables"] = cur_dc_tbls
        dc_essays.append(cur_dc)

    return {
        "sources": {
            "at20_2025_essays": {
                "source_file": "Đề thi/Cuối kỳ 2025 - AT20/Đề tự luận 2025 AT20.docx",
                "count": len(at20_essays),
                "questions": at20_essays,
            },
            "tu_luan_docx": {
                "source_file": "Tài liệu/Tự luận.docx",
                "count": len(tl_essays),
                "with_existing_answer": sum(1 for x in tl_essays if x["has_existing_answer"]),
                "without_answer": sum(1 for x in tl_essays if not x["has_existing_answer"]),
                "questions": tl_essays,
            },
            "de_cuong_cu_docx": {
                "source_file": "Tài liệu/Đề cương tự luận (cũ).docx",
                "count": len(dc_essays),
                "table_count": len(dc_tables),
                "note": "Tài liệu soạn năm 2020, dừng ở Đại hội XII (cần bổ sung Đại hội XIII từ giáo trình 2021).",
                "questions": dc_essays,
                "comparison_tables": dc_tables,
            },
        }
    }


def render_pdfs():
    import pymupdf

    SCRATCH_RENDER_DIR.mkdir(parents=True, exist_ok=True)
    pdfs = [
        ("thay_cuong", SOURCE_DIR / "Đề thi" / "giữa kỳ thầy Cường.pdf", 2.0),
        ("at17", SOURCE_DIR / "Đề thi" / "Trắc nghiệm cuối kỳ AT17.pdf", 1.8),
        ("ct8", SOURCE_DIR / "Đề thi" / "Giua ki CT8.pdf", 1.8),
    ]
    for name, pdf_path, zoom in pdfs:
        out_dir = SCRATCH_RENDER_DIR / name
        out_dir.mkdir(parents=True, exist_ok=True)
        doc = pymupdf.open(pdf_path)
        for idx, page in enumerate(doc):
            out_file = out_dir / f"page_{idx + 1:02d}.png"
            if not out_file.exists():
                pix = page.get_pixmap(matrix=pymupdf.Matrix(zoom, zoom))
                pix.save(str(out_file))
        print(f"Rendered {name}: {len(doc)} pages -> {out_dir}")


if __name__ == "__main__":
    import sys

    RAW_DIR.mkdir(parents=True, exist_ok=True)
    cmd = sys.argv[1] if len(sys.argv) > 1 else "docx"
    if cmd in ("docx", "all"):
        tn = parse_docx_trac_nghiem()
        out_tn = RAW_DIR / "docx_trac_nghiem.json"
        out_tn.write_text(json.dumps(tn, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Saved {out_tn}: {tn['total_questions']} questions, needs_repair={tn['needs_repair_count']}")

        es = parse_essays()
        out_es = RAW_DIR / "essays_raw.json"
        out_es.write_text(json.dumps(es, ensure_ascii=False, indent=2), encoding="utf-8")
        s = es["sources"]
        print(
            f"Saved {out_es}: AT20={s['at20_2025_essays']['count']}, "
            f"TuLuan={s['tu_luan_docx']['count']} (answered={s['tu_luan_docx']['with_existing_answer']}, empty={s['tu_luan_docx']['without_answer']}), "
            f"DeCuong={s['de_cuong_cu_docx']['count']} (tables={s['de_cuong_cu_docx']['table_count']})"
        )
    if cmd in ("render", "all"):
        render_pdfs()
