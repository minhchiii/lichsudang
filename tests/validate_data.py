#!/usr/bin/env python3
"""Bộ kiểm định tự động toàn diện cho 6 file JSON trong public/data/ và tài nguyên giáo trình."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

ROOT_DIR = Path(__file__).resolve().parent.parent
PUBLIC_DIR = ROOT_DIR / "public"
PUBLIC_DATA_DIR = PUBLIC_DIR / "data"
TEXTBOOK_IMG_DIR = PUBLIC_DIR / "textbook_pages"
RAW_TEXTBOOK_FILE = ROOT_DIR / "data" / "raw" / "textbook_pages.json"

VALID_CHAPTERS = {0, 1, 2, 3}
VALID_CONGRESS_TAGS = {f"DH-{r}" for r in ("I", "II", "III", "IV", "V", "VI", "VII", "VIII", "IX", "X", "XI", "XII", "XIII")}
VALID_EXAM_SOURCE_IDS = {"at20-2025", "thay-cuong", "at17", "ct8", "kthp-2020-2021", "bank-238"}
VALID_EXAM_TYPES = {"cuoi-ky", "giua-ky", "ngan-hang"}
VALID_ESSAY_SOURCE_IDS = {"at20-2025", "tu-luan-29", "de-cuong-cu", "pdf-p216"}
VALID_ESSAY_CATEGORIES = {"ly-thuyet", "so-sanh", "lien-he-thuc-tien", "dai-hoi"}
VALID_CITATION_STATUSES = {"verified", "needs_verification"}
VALID_ERAS = {
    "truoc-1945",
    "khang-chien-1945-1975",
    "ca-nuoc-xhcn-1975-1985",
    "doi-moi-1986-nay",
}
VALID_FLASHCARD_TYPES = {
    "moc-thoi-gian",
    "van-kien",
    "dai-hoi",
    "hoi-nghi-tw",
    "nhan-vat-khai-niem",
}

OPTION_PREFIX_RE = re.compile(r"^\s*(?:\*|[A-Da-d][\.\)\:])\s*")
OCR_SPACED_YEAR_RE = re.compile(r"(?<!\d)[12]\s+\d\s+\d\s+\d(?!\d)")
TYPO_4_SAN_RE = re.compile(r"\b4\s+sản\b", re.IGNORECASE)
CLIPPED_RE = re.compile(r"\[clipped\]", re.IGNORECASE)
WATERMARK_RE = re.compile(r"photokhoahoc", re.IGNORECASE)
PAGE_IMG_RE = re.compile(r"^/textbook_pages/(p(\d{3})\.webp|p216_essays\.webp)$")


def expected_pdf_page(printed_page: int) -> int | None:
    if printed_page == 11:
        return 1
    if 12 <= printed_page <= 439:
        return (printed_page - 8) // 2
    return None


def norm_alnum(text: str) -> str:
    text = text.lower().replace("–", "-").replace("—", "-").replace("…", "...")
    # Gộp chữ số bị giãn trong OCR textbook_pages (vd "1 9 4 5" -> "1945") khi đối chiếu quote
    text = re.sub(r"(?<=\d)\s+(?=\d)", "", text)
    return re.sub(r"[^\w\s]", " ", text, flags=re.UNICODE)


def iter_strings(obj: Any, path: str = "") -> list[tuple[str, str]]:
    out: list[tuple[str, str]] = []
    if isinstance(obj, str):
        out.append((path, obj))
    elif isinstance(obj, list):
        for idx, val in enumerate(obj):
            out.extend(iter_strings(val, f"{path}[{idx}]"))
    elif isinstance(obj, dict):
        for k, v in obj.items():
            out.extend(iter_strings(v, f"{path}.{k}" if path else k))
    return out


def check_hygiene(data: Any, filename: str, errors: list[str]) -> None:
    for path, text in iter_strings(data):
        if WATERMARK_RE.search(text):
            errors.append(f"[{filename}] Phát hiện watermark 'Photokhoahoc' tại {path}: {text[:80]!r}")
        if OCR_SPACED_YEAR_RE.search(text):
            errors.append(f"[{filename}] Phát hiện năm bị giãn OCR tại {path}: {text[:80]!r}")
        if TYPO_4_SAN_RE.search(text):
            errors.append(f"[{filename}] Phát hiện lỗi OCR '4 sản' tại {path}: {text[:80]!r}")
        if CLIPPED_RE.search(text):
            errors.append(f"[{filename}] Phát hiện '[clipped]' tại {path}: {text[:80]!r}")


def check_page_images_and_pdf_page(
    page_images: Any,
    pdf_page: Any,
    has_pdf_page_field: bool,
    context: str,
    errors: list[str],
) -> list[int]:
    printed_nums: list[int] = []
    if not isinstance(page_images, list):
        errors.append(f"{context}: pageImages phải là list")
        return printed_nums

    pdf_pages_from_imgs: list[int] = []
    for img in page_images:
        if not isinstance(img, str):
            errors.append(f"{context}: pageImage không phải string: {img!r}")
            continue
        m = PAGE_IMG_RE.match(img)
        if not m:
            errors.append(f"{context}: đường dẫn pageImage sai quy chuẩn: {img!r}")
            continue
        asset_path = PUBLIC_DIR / img.lstrip("/")
        if not asset_path.exists():
            errors.append(f"{context}: thiếu file ảnh thật trong public/: {img}")
        if m.group(2):
            pnum = int(m.group(2))
            printed_nums.append(pnum)
            epdf = expected_pdf_page(pnum)
            if epdf is None:
                errors.append(f"{context}: số trang sách ngoài khoảng 11..439: {pnum}")
            else:
                pdf_pages_from_imgs.append(epdf)
        elif img.endswith("p216_essays.webp"):
            pdf_pages_from_imgs.append(216)

    if has_pdf_page_field:
        if pdf_page is not None:
            if not isinstance(pdf_page, int):
                errors.append(f"{context}: pdfPage phải là int hoặc null, nhận {pdf_page!r}")
            elif pdf_pages_from_imgs and pdf_page not in pdf_pages_from_imgs:
                errors.append(
                    f"{context}: pdfPage={pdf_page} không khớp công thức từ pageImages={page_images} "
                    f"(kỳ vọng thuộc {sorted(set(pdf_pages_from_imgs))})"
                )
    return printed_nums


def validate_questions(
    questions: list[dict[str, Any]],
    tb_by_page: dict[int, str],
    errors: list[str],
) -> set[str]:
    if not isinstance(questions, list) or len(questions) != 335:
        errors.append(f"questions.json phải có đúng 335 câu, hiện có {len(questions) if isinstance(questions, list) else type(questions)}")
        if not isinstance(questions, list):
            return set()

    qids: set[str] = set()
    for idx, q in enumerate(questions):
        ctx = f"questions[{idx}] ({q.get('id', '?')})"
        expected_id = f"Q{idx + 1:03d}"
        if q.get("id") != expected_id:
            errors.append(f"{ctx}: id kỳ vọng {expected_id}, nhận {q.get('id')!r}")
        qids.add(str(q.get("id")))

        if not isinstance(q.get("question"), str) or not q["question"].strip():
            errors.append(f"{ctx}: thiếu question text")
        if q.get("chapter") not in VALID_CHAPTERS:
            errors.append(f"{ctx}: chapter không hợp lệ: {q.get('chapter')!r}")
        if not isinstance(q.get("chapterTitle"), str) or not q["chapterTitle"].strip():
            errors.append(f"{ctx}: thiếu chapterTitle")
        if not isinstance(q.get("explanation"), str) or not q["explanation"].strip():
            errors.append(f"{ctx}: thiếu explanation")

        tags = q.get("congressTags")
        if not isinstance(tags, list) or any(t not in VALID_CONGRESS_TAGS for t in tags):
            errors.append(f"{ctx}: congressTags không hợp lệ: {tags!r}")

        opts = q.get("options")
        if not isinstance(opts, list) or len(opts) != 4:
            errors.append(f"{ctx}: phải có đúng 4 options, nhận {len(opts) if isinstance(opts, list) else opts!r}")
        else:
            opt_ids: list[str] = []
            opt_texts_norm: list[str] = []
            for oidx, opt in enumerate(opts):
                oid = opt.get("id")
                otext = opt.get("text")
                if not isinstance(oid, str) or not oid.strip():
                    errors.append(f"{ctx}.options[{oidx}]: thiếu id")
                else:
                    opt_ids.append(oid)
                if not isinstance(otext, str) or not otext.strip():
                    errors.append(f"{ctx}.options[{oidx}]: thiếu text")
                else:
                    if OPTION_PREFIX_RE.match(otext):
                        errors.append(f"{ctx}.options[{oidx}]: vẫn còn nhãn A./B./C./D. hoặc '*' đầu dòng: {otext!r}")
                    opt_texts_norm.append(otext.strip().lower())
            if len(set(opt_ids)) != 4:
                errors.append(f"{ctx}: option ids bị trùng: {opt_ids}")
            if len(set(opt_texts_norm)) != 4:
                errors.append(f"{ctx}: có 2 phương án trùng nội dung: {opt_texts_norm}")
            if q.get("correctOptionId") not in opt_ids:
                errors.append(f"{ctx}: correctOptionId={q.get('correctOptionId')!r} không khớp {opt_ids}")

        sources = q.get("examSources")
        if not isinstance(sources, list) or not sources:
            errors.append(f"{ctx}: examSources rỗng hoặc sai kiểu")
        else:
            for sidx, src in enumerate(sources):
                if src.get("examId") not in VALID_EXAM_SOURCE_IDS:
                    errors.append(f"{ctx}.examSources[{sidx}]: examId không hợp lệ: {src.get('examId')!r}")
                if not isinstance(src.get("examName"), str) or not src["examName"].strip():
                    errors.append(f"{ctx}.examSources[{sidx}]: thiếu examName")
                if not isinstance(src.get("originalNumber"), int) or src["originalNumber"] <= 0:
                    errors.append(f"{ctx}.examSources[{sidx}]: originalNumber không hợp lệ: {src.get('originalNumber')!r}")

        cit = q.get("citation")
        if not isinstance(cit, dict):
            errors.append(f"{ctx}: thiếu citation object")
            continue
        for k in ("chapterSection", "printedPage"):
            if not isinstance(cit.get(k), str) or not cit[k].strip():
                errors.append(f"{ctx}.citation: thiếu {k}")
        status = cit.get("status")
        if status not in VALID_CITATION_STATUSES:
            errors.append(f"{ctx}.citation: status không hợp lệ: {status!r}")

        pnums = check_page_images_and_pdf_page(
            cit.get("pageImages"),
            cit.get("pdfPage"),
            True,
            f"{ctx}.citation",
            errors,
        )

        quote = cit.get("verbatimQuote")
        if not isinstance(quote, str):
            errors.append(f"{ctx}.citation: verbatimQuote không phải string")
        elif status == "verified":
            if not quote.strip():
                errors.append(f"{ctx}.citation: status=verified nhưng verbatimQuote rỗng")
            if not pnums:
                errors.append(f"{ctx}.citation: status=verified nhưng không có pageImages")
            else:
                text_pool = " ".join(tb_by_page.get(p, "") for p in pnums)
                q_words = set(norm_alnum(quote).split())
                t_words = set(norm_alnum(text_pool).split())
                overlap = len(q_words & t_words) / max(1, len(q_words))
                if overlap < 0.75:
                    errors.append(
                        f"{ctx}.citation: verbatimQuote không khớp đủ văn bản textbook_pages.json "
                        f"(overlap={overlap:.2f}, pages={pnums}, quote={quote[:70]!r})"
                    )

    return qids


def validate_exam_sets(exam_sets: list[dict[str, Any]], valid_qids: set[str], errors: list[str]) -> None:
    if not isinstance(exam_sets, list) or len(exam_sets) != 6:
        errors.append(f"exam_sets.json phải có 6 bộ đề, hiện có {len(exam_sets) if isinstance(exam_sets, list) else type(exam_sets)}")
        if not isinstance(exam_sets, list):
            return

    seen_ids: set[str] = set()
    for idx, es in enumerate(exam_sets):
        ctx = f"exam_sets[{idx}] ({es.get('id', '?')})"
        eid = es.get("id")
        if eid not in VALID_EXAM_SOURCE_IDS:
            errors.append(f"{ctx}: id không hợp lệ: {eid!r}")
        if eid in seen_ids:
            errors.append(f"{ctx}: trùng id {eid!r}")
        seen_ids.add(str(eid))
        for k in ("title", "shortName", "description"):
            if not isinstance(es.get(k), str) or not es[k].strip():
                errors.append(f"{ctx}: thiếu {k}")
        if not isinstance(es.get("durationMinutes"), int) or es["durationMinutes"] <= 0:
            errors.append(f"{ctx}: durationMinutes không hợp lệ")
        if es.get("examType") not in VALID_EXAM_TYPES:
            errors.append(f"{ctx}: examType không hợp lệ: {es.get('examType')!r}")
        qids = es.get("questionIds")
        if not isinstance(qids, list) or not qids:
            errors.append(f"{ctx}: questionIds rỗng hoặc sai kiểu")
        else:
            missing = [q for q in qids if q not in valid_qids]
            if missing:
                errors.append(f"{ctx}: chứa questionIds không tồn tại: {missing}")
            if len(set(qids)) != len(qids):
                errors.append(f"{ctx}: chứa questionId trùng lặp")


def validate_essays(essays: list[dict[str, Any]], errors: list[str]) -> None:
    if not isinstance(essays, list) or not essays:
        errors.append("essays.json phải là JSON array không rỗng")
        return

    found_sources: set[str] = set()
    seen_ids: set[str] = set()
    for idx, e in enumerate(essays):
        ctx = f"essays[{idx}] ({e.get('id', '?')})"
        eid = e.get("id")
        if not isinstance(eid, str) or not eid.strip() or eid in seen_ids:
            errors.append(f"{ctx}: id thiếu hoặc trùng")
        seen_ids.add(str(eid))

        for k in ("title", "chapterTitle", "studentReflection"):
            if not isinstance(e.get(k), str) or not e[k].strip():
                errors.append(f"{ctx}: thiếu {k}")
        if e.get("chapter") not in VALID_CHAPTERS:
            errors.append(f"{ctx}: chapter không hợp lệ: {e.get('chapter')!r}")
        if e.get("category") not in VALID_ESSAY_CATEGORIES:
            errors.append(f"{ctx}: category không hợp lệ: {e.get('category')!r}")
        if "congressTags" in e and e["congressTags"] is not None:
            if not isinstance(e["congressTags"], list) or any(t not in VALID_CONGRESS_TAGS for t in e["congressTags"]):
                errors.append(f"{ctx}: congressTags không hợp lệ")

        sources = e.get("sources")
        if not isinstance(sources, list) or not sources:
            errors.append(f"{ctx}: thiếu sources")
        else:
            for s in sources:
                sid = s.get("sourceId")
                if sid not in VALID_ESSAY_SOURCE_IDS:
                    errors.append(f"{ctx}: sourceId không hợp lệ: {sid!r}")
                else:
                    found_sources.add(sid)
                if not isinstance(s.get("sourceName"), str) or not s["sourceName"].strip():
                    errors.append(f"{ctx}: source thiếu sourceName")

        outline = e.get("outline")
        if not isinstance(outline, dict):
            errors.append(f"{ctx}: thiếu outline")
        else:
            if not isinstance(outline.get("introduction"), list) or not outline["introduction"]:
                errors.append(f"{ctx}.outline: introduction phải là mảng không rỗng")
            if not isinstance(outline.get("body"), list) or not outline["body"]:
                errors.append(f"{ctx}.outline: body phải là mảng không rỗng")
            if not isinstance(outline.get("conclusion"), list) or not outline["conclusion"]:
                errors.append(f"{ctx}.outline: conclusion phải là mảng không rỗng")

        if not isinstance(e.get("keywords"), list) or not e["keywords"]:
            errors.append(f"{ctx}: keywords phải là mảng không rỗng")

        rubric = e.get("rubricChecklist")
        if not isinstance(rubric, list) or not rubric:
            errors.append(f"{ctx}: rubricChecklist rỗng hoặc sai kiểu")
        else:
            total_w = 0
            for r in rubric:
                if not isinstance(r.get("id"), str) or not isinstance(r.get("label"), str):
                    errors.append(f"{ctx}: rubric item thiếu id/label: {r!r}")
                w = r.get("weight")
                if not isinstance(w, (int, float)) or w <= 0:
                    errors.append(f"{ctx}: rubric weight không hợp lệ: {w!r}")
                else:
                    total_w += w
            if total_w != 100:
                errors.append(f"{ctx}: tổng weight rubricChecklist={total_w} (yêu cầu 100)")

        cit = e.get("citation")
        if not isinstance(cit, dict):
            errors.append(f"{ctx}: thiếu citation")
        else:
            for k in ("chapterSection", "printedPage", "keyQuote"):
                if not isinstance(cit.get(k), str) or not cit[k].strip():
                    errors.append(f"{ctx}.citation: thiếu {k}")
            if cit.get("status") not in VALID_CITATION_STATUSES:
                errors.append(f"{ctx}.citation: status không hợp lệ")
            check_page_images_and_pdf_page(cit.get("pageImages"), cit.get("pdfPage"), True, f"{ctx}.citation", errors)

    missing_sources = VALID_ESSAY_SOURCE_IDS - found_sources
    if missing_sources:
        errors.append(f"essays.json thiếu các nguồn bắt buộc: {sorted(missing_sources)}")


def validate_comparisons(comparisons: list[dict[str, Any]], errors: list[str]) -> None:
    if not isinstance(comparisons, list) or len(comparisons) < 3:
        errors.append(f"comparisons.json phải có ít nhất 3 bảng, hiện có {len(comparisons) if isinstance(comparisons, list) else type(comparisons)}")
        return

    for idx, cmp_tbl in enumerate(comparisons):
        ctx = f"comparisons[{idx}] ({cmp_tbl.get('id', '?')})"
        for k in ("id", "title", "subtitle", "keyTakeaway"):
            if not isinstance(cmp_tbl.get(k), str) or not cmp_tbl[k].strip():
                errors.append(f"{ctx}: thiếu {k}")
        if cmp_tbl.get("chapter") not in VALID_CHAPTERS:
            errors.append(f"{ctx}: chapter không hợp lệ")
        cols = cmp_tbl.get("columns")
        rows = cmp_tbl.get("rows")
        if not isinstance(cols, list) or not cols:
            errors.append(f"{ctx}: thiếu columns")
            continue
        col_keys = [c.get("key") for c in cols]
        if not isinstance(rows, list) or not rows:
            errors.append(f"{ctx}: thiếu rows")
        else:
            for ridx, r in enumerate(rows):
                if not isinstance(r.get("criterion"), str) or not r["criterion"].strip():
                    errors.append(f"{ctx}.rows[{ridx}]: thiếu criterion")
                cells = r.get("cells")
                if not isinstance(cells, dict) or any(ck not in cells for ck in col_keys):
                    errors.append(f"{ctx}.rows[{ridx}]: cells thiếu khóa của column {col_keys}")
        cit = cmp_tbl.get("citation")
        if not isinstance(cit, dict):
            errors.append(f"{ctx}: thiếu citation")
        else:
            check_page_images_and_pdf_page(cit.get("pageImages"), None, False, f"{ctx}.citation", errors)

    # Kiểm tra bảng 3 có Đại hội XIII
    table3_text = json.dumps(comparisons[2], ensure_ascii=False)
    if "Đại hội XIII" not in table3_text and "XIII" not in table3_text:
        errors.append("comparisons[2] (Bảng 3) không có nội dung Đại hội XIII")


def validate_congresses(congresses: list[dict[str, Any]], errors: list[str]) -> None:
    if not isinstance(congresses, list) or len(congresses) != 13:
        errors.append(f"congresses.json phải có đúng 13 kỳ Đại hội, hiện có {len(congresses) if isinstance(congresses, list) else type(congresses)}")
        if not isinstance(congresses, list):
            return

    for idx, c in enumerate(congresses):
        ctx = f"congresses[{idx}] ({c.get('id', '?')})"
        if c.get("id") not in VALID_CONGRESS_TAGS:
            errors.append(f"{ctx}: id không hợp lệ")
        if c.get("order") != idx + 1:
            errors.append(f"{ctx}: order kỳ vọng {idx + 1}, nhận {c.get('order')!r}")
        for k in ("romanNumeral", "name", "partyNameAtTime", "time", "location", "generalSecretary", "context"):
            if not isinstance(c.get(k), str) or not c[k].strip():
                errors.append(f"{ctx}: thiếu {k}")
        if not isinstance(c.get("year"), int):
            errors.append(f"{ctx}: year phải là int")
        if c.get("chapter") not in VALID_CHAPTERS:
            errors.append(f"{ctx}: chapter không hợp lệ")
        if c.get("era") not in VALID_ERAS:
            errors.append(f"{ctx}: era không hợp lệ: {c.get('era')!r}")
        for arr_k in ("corePolicies", "breakthroughs"):
            if not isinstance(c.get(arr_k), list) or not c[arr_k]:
                errors.append(f"{ctx}: {arr_k} phải là mảng không rỗng")
        cit = c.get("citation")
        if not isinstance(cit, dict):
            errors.append(f"{ctx}: thiếu citation")
        else:
            check_page_images_and_pdf_page(cit.get("pageImages"), cit.get("pdfPage"), True, f"{ctx}.citation", errors)


def validate_flashcards(flashcards: list[dict[str, Any]], errors: list[str]) -> None:
    if not isinstance(flashcards, list) or not flashcards:
        errors.append("flashcards.json phải là JSON array không rỗng")
        return

    seen_ids: set[str] = set()
    for idx, fc in enumerate(flashcards):
        ctx = f"flashcards[{idx}] ({fc.get('id', '?')})"
        fid = fc.get("id")
        if not isinstance(fid, str) or fid in seen_ids:
            errors.append(f"{ctx}: id thiếu hoặc trùng")
        seen_ids.add(str(fid))
        for k in ("front", "back", "dateLabel"):
            if not isinstance(fc.get(k), str) or not fc[k].strip():
                errors.append(f"{ctx}: thiếu {k}")
        if not isinstance(fc.get("sortYear"), int):
            errors.append(f"{ctx}: sortYear phải là int")
        if fc.get("chapter") not in VALID_CHAPTERS:
            errors.append(f"{ctx}: chapter không hợp lệ")
        if fc.get("type") not in VALID_FLASHCARD_TYPES:
            errors.append(f"{ctx}: type không hợp lệ: {fc.get('type')!r}")
        if "congressTag" in fc and fc["congressTag"] is not None:
            if fc["congressTag"] not in VALID_CONGRESS_TAGS:
                errors.append(f"{ctx}: congressTag không hợp lệ: {fc['congressTag']!r}")
        if "pageImage" in fc and fc["pageImage"] is not None:
            check_page_images_and_pdf_page([fc["pageImage"]], None, False, ctx, errors)


def main() -> int:
    errors: list[str] = []

    with RAW_TEXTBOOK_FILE.open("r", encoding="utf-8") as f:
        tb_pages = json.load(f)
    tb_by_page = {p["printed_page"]: p["text"] for p in tb_pages}

    datasets: dict[str, Any] = {}
    for fname in (
        "questions.json",
        "exam_sets.json",
        "essays.json",
        "comparisons.json",
        "congresses.json",
        "flashcards.json",
    ):
        fpath = PUBLIC_DATA_DIR / fname
        if not fpath.exists():
            errors.append(f"Thiếu file bắt buộc: {fpath}")
            continue
        with fpath.open("r", encoding="utf-8") as f:
            data = json.load(f)
        datasets[fname] = data
        check_hygiene(data, fname, errors)

    valid_qids: set[str] = set()
    if "questions.json" in datasets:
        valid_qids = validate_questions(datasets["questions.json"], tb_by_page, errors)
    if "exam_sets.json" in datasets:
        validate_exam_sets(datasets["exam_sets.json"], valid_qids, errors)
    if "essays.json" in datasets:
        validate_essays(datasets["essays.json"], errors)
    if "comparisons.json" in datasets:
        validate_comparisons(datasets["comparisons.json"], errors)
    if "congresses.json" in datasets:
        validate_congresses(datasets["congresses.json"], errors)
    if "flashcards.json" in datasets:
        validate_flashcards(datasets["flashcards.json"], errors)

    print("=== KẾT QUẢ KIỂM ĐỊNH DỮ LIỆU (tests/validate_data.py) ===")
    if "questions.json" in datasets:
        qs = datasets["questions.json"]
        ver = sum(1 for q in qs if q["citation"]["status"] == "verified")
        print(f"- questions.json  : {len(qs)} câu (verified={ver}, needs_verification={len(qs) - ver})")
    if "exam_sets.json" in datasets:
        print(f"- exam_sets.json  : {len(datasets['exam_sets.json'])} bộ đề")
    if "essays.json" in datasets:
        print(f"- essays.json     : {len(datasets['essays.json'])} câu tự luận")
    if "comparisons.json" in datasets:
        print(f"- comparisons.json: {len(datasets['comparisons.json'])} bảng so sánh")
    if "congresses.json" in datasets:
        print(f"- congresses.json : {len(datasets['congresses.json'])} kỳ Đại hội")
    if "flashcards.json" in datasets:
        print(f"- flashcards.json : {len(datasets['flashcards.json'])} thẻ ghi nhớ")

    if errors:
        print(f"\n[FAIL] Phát hiện {len(errors)} lỗi:")
        for err in errors[:50]:
            print(f"  - {err}")
        if len(errors) > 50:
            print(f"  ... và {len(errors) - 50} lỗi khác.")
        return 1

    print("\n[PASS] 0 errors — Toàn bộ 6 file JSON, ảnh giáo trình, trích dẫn và rubric đạt chuẩn 100%.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
