#!/usr/bin/env python3
"""
CLI and reusable BM25 + historical-entity pre-retrieval utility for the 2021
Vietnamese Communist Party History textbook (data/raw/textbook_pages.json).

Usage:
  python scripts/search_textbook.py --page 256
  python scripts/search_textbook.py --page 256-258
  python scripts/search_textbook.py --query "Đại hội VI đổi mới cơ chế quản lý" --top 5
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
TEXTBOOK_PATH = ROOT / "data" / "raw" / "textbook_pages.json"

WATERMARK_RES = [
    re.compile(r"photokhoahoc\s*[@a-z0-9.\-_]*", re.IGNORECASE),
    re.compile(r"gmail\.c[oö0][mnr]?", re.IGNORECASE),
    re.compile(r"zalo\s*[:;\-]?\s*0?912[\s.\-]*447[\s.\-]*854", re.IGNORECASE),
    re.compile(r"[-–—]?\s*zalo\s*[:;\-]?\s*[0-9\s]{4,}", re.IGNORECASE),
    re.compile(r"0912\s*447\s*854", re.IGNORECASE),
]

STOPWORDS = {
    "là", "của", "và", "các", "những", "trong", "cho", "về", "với", "được",
    "tại", "năm", "nào", "gì", "sau", "đây", "khi", "đã", "đến", "từ", "theo",
    "một", "nhằm", "để", "nước", "ta", "việt", "nam", "đảng", "cộng", "sản",
    "cách", "mạng", "dưới", "trên", "này", "đó", "như", "thế", "không", "có",
    "nhất", "lần", "thứ", "câu", "chọn", "phương", "án", "đúng", "hãy", "chỉ",
    "ra", "vào", "qua", "bởi", "vì", "sao", "nêu", "xác", "định", "đề", "cơ",
}

CONGRESS_PAGE_RANGES: dict[str, tuple[int, int]] = {
    "DH-I": (82, 84),
    "DH-II": (160, 166),
    "DH-III": (193, 197),
    "DH-IV": (242, 247),
    "DH-V": (251, 256),
    "DH-VI": (260, 266),
    "DH-VII": (272, 278),
    "DH-VIII": (285, 290),
    "DH-IX": (296, 302),
    "DH-X": (310, 316),
    "DH-XI": (335, 351),
    "DH-XII": (367, 373),
    "DH-XIII": (386, 395),
}

ROMAN_BY_INT = {
    1: "I", 2: "II", 3: "III", 4: "IV", 5: "V", 6: "VI", 7: "VII",
    8: "VIII", 9: "IX", 10: "X", 11: "XI", 12: "XII", 13: "XIII",
}
INT_BY_ROMAN = {v.lower(): k for k, v in ROMAN_BY_INT.items()}
WORD_TO_INT = {
    "nhất": 1, "một": 1, "hai": 2, "ba": 3, "tư": 4, "bốn": 4,
    "năm": 5, "sáu": 6, "bảy": 7, "tám": 8, "chín": 9, "mười": 10,
    "mười một": 11, "mười hai": 12, "mười ba": 13,
}

KEY_PHRASES = [
    "cương lĩnh chính trị đầu tiên",
    "chính cương vắn tắt",
    "sách lược vắn tắt",
    "luận cương chính trị",
    "chính cương đảng lao động",
    "tuyên ngôn độc lập",
    "kháng chiến kiến quốc",
    "toàn quốc kháng chiến",
    "lời kêu gọi toàn quốc kháng chiến",
    "chiến dịch việt bắc",
    "chiến dịch biên giới",
    "điện biên phủ trên không",
    "điện biên phủ",
    "kế hoạch nava",
    "kế hoạch rơve",
    "hiệp định sơ bộ",
    "tạm ước",
    "hiệp định giơnevơ",
    "hiệp định pari",
    "đồng khởi",
    "chiến tranh đơn phương",
    "chiến tranh đặc biệt",
    "chiến tranh cục bộ",
    "việt nam hóa chiến tranh",
    "đô lương",
    "bắc sơn",
    "nam kỳ",
    "ba tơ",
    "vô sản hóa",
    "xô viết nghệ tĩnh",
    "mặt trận việt minh",
    "mặt trận dân chủ",
    "nhật pháp bắn nhau",
    "tổng khởi nghĩa",
    "hiến pháp đầu tiên",
    "giặc đói",
    "giặc dốt",
    "giặc ngoại xâm",
    "chỉ thị 100",
    "khoán 10",
    "nghị quyết 10",
    "chỉ thị 05",
    "nghị quyết 36",
    "nghị quyết trung ương 4",
    "nghị quyết trung ương 8",
    "kinh tế biển",
    "hội nghị trung ương 6",
    "hội nghị trung ương 7",
    "hội nghị trung ương 8",
    "hội nghị bộ chính trị",
    "sản xuất bung ra",
    "giá lương tiền",
    "ba chương trình kinh tế",
    "kinh tế thị trường định hướng xã hội chủ nghĩa",
    "nhà nước pháp quyền",
    "kinh tế tư nhân",
    "tiên tiến đậm đà bản sắc dân tộc",
    "dân giàu nước mạnh",
    "cơ đồ tiềm lực vị thế",
    "đối tác chiến lược",
    "liên hợp quốc",
    "asean",
    "wto",
    "bình thường hóa quan hệ",
    "chiến tranh biên giới",
    "gạc ma",
    "trường sa",
    "hoàng sa",
]


def clean_text_watermark(text: str) -> str:
    out = unicodedata.normalize("NFC", text)
    for pat in WATERMARK_RES:
        out = pat.sub("", out)
    # Remove stray single line 'alo:' left by OCR watermark
    out = re.sub(r"(?m)^\s*alo:\s*$", "", out)
    out = re.sub(r"\n{3,}", "\n\n", out)
    return out.strip()


def normalize_for_tokens(text: str) -> str:
    s = unicodedata.normalize("NFC", text).lower()
    s = re.sub(r"\b(1)\s*(9)\s*([2-9])\s*(\d)(?!\d)", r"\1\2\3\4", s)
    s = re.sub(r"\b(2)\s*(0)\s*([0-4])\s*(\d)(?!\d)", r"\1\2\3\4", s)
    s = re.sub(r"[^\w\s]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def tokenize(text: str, drop_stopwords: bool = True) -> list[str]:
    norm = normalize_for_tokens(text)
    toks = norm.split()
    if drop_stopwords:
        toks = [t for t in toks if t not in STOPWORDS and len(t) > 1]
    return toks


def extract_years(text: str) -> set[str]:
    norm = normalize_for_tokens(text)
    return {
        m.group(0)
        for m in re.finditer(r"\b(?:18[5-9]\d|19\d\d|20[0-4]\d)\b", norm)
    }


def extract_congress_tags(text: str) -> list[str]:
    s = unicodedata.normalize("NFC", text).lower()
    s = re.sub(r"\b(1)\s*(9)\s*([2-9])\s*(\d)(?!\d)", r"\1\2\3\4", s)
    found: set[int] = set()

    patterns = [
        r"(?:đại hội|đh|lần thứ|khóa)\s+(xiii|xii|xi|x|ix|viii|vii|vi|v|iv|iii|ii|i)\b",
        r"(?:đại hội|đại hội đại biểu toàn quốc)(?:\s+của\s+đảng)?\s+lần\s+thứ\s+(\d{1,2}|nhất|hai|ba|tư|bốn|năm|sáu|bảy|tám|chín|mười(?:\s+(?:một|hai|ba))?)\b",
        r"đại hội\s+(\d{1,2})\b",
        r"khóa\s+(xiii|xii|xi|x|ix|viii|vii|vi|v|iv|iii|ii|i)\b",
    ]
    for pat in patterns:
        for m in re.finditer(pat, s):
            raw_val = m.group(1).strip()
            if raw_val in INT_BY_ROMAN:
                found.add(INT_BY_ROMAN[raw_val])
            elif raw_val in WORD_TO_INT:
                found.add(WORD_TO_INT[raw_val])
            elif raw_val.isdigit():
                num = int(raw_val)
                if 1 <= num <= 13:
                    found.add(num)

    # Known unambiguous landmark phrases -> congress tag
    if "cương lĩnh 2011" in s or "cương lĩnh xây dựng đất nước" in s and "bổ sung, phát triển năm 2011" in s:
        found.add(11)
    if "cương lĩnh năm 1991" in s or "cương lĩnh 1991" in s or "cương lĩnh xây dựng đất nước trong thời kỳ quá độ" in s and "1991" in s:
        found.add(7)
    if "đại hội đổi mới" in s:
        found.add(6)

    return [f"DH-{ROMAN_BY_INT[n]}" for n in sorted(found)]


def normalize_chapter_id(raw_chapter: int) -> int:
    # Textbook pages 409-434 have chapter=4 (Kết luận), which maps to ChapterId 3 in schema.ts
    return 3 if raw_chapter >= 3 else raw_chapter


class TextbookIndex:
    def __init__(self, textbook_path: Path = TEXTBOOK_PATH, include_toc: bool = False) -> None:
        raw_pages: list[dict[str, Any]] = json.loads(textbook_path.read_text(encoding="utf-8"))
        self.all_pages: dict[int, dict[str, Any]] = {}
        self.docs: list[dict[str, Any]] = []

        for entry in raw_pages:
            cleaned = clean_text_watermark(entry.get("text", ""))
            rec = {
                "printed_page": int(entry["printed_page"]),
                "pdf_page": int(entry["pdf_page"]),
                "side": entry.get("side", ""),
                "chapter": normalize_chapter_id(int(entry.get("chapter", 0))),
                "raw_chapter": int(entry.get("chapter", 0)),
                "image_path": entry.get("image_path", ""),
                "text": cleaned,
                "norm_text": normalize_for_tokens(cleaned),
                "years": extract_years(cleaned),
            }
            self.all_pages[rec["printed_page"]] = rec
            if include_toc or rec["printed_page"] <= 434:
                toks = tokenize(cleaned, drop_stopwords=True)
                rec["tokens"] = toks
                rec["tf"] = Counter(toks)
                rec["len"] = len(toks)
                self.docs.append(rec)

        self.N = len(self.docs)
        self.avgdl = sum(d["len"] for d in self.docs) / max(1, self.N)
        self.df: Counter[str] = Counter()
        for d in self.docs:
            self.df.update(d["tf"].keys())

    def get_page(self, printed_page: int) -> dict[str, Any] | None:
        return self.all_pages.get(printed_page)

    def _bm25_idf(self, term: str) -> float:
        n_q = self.df.get(term, 0)
        return math.log(1.0 + (self.N - n_q + 0.5) / (n_q + 0.5))

    def _extract_snippet(
        self,
        text: str,
        query_terms: set[str],
        phrases: list[str],
        years: set[str],
        max_len: int = 400,
    ) -> str:
        clean = re.sub(r"\s+", " ", text).strip()
        if len(clean) <= max_len:
            return clean

        # Score overlapping windows of ~380 chars stepping by 60 chars
        win = max_len
        step = 60
        best_pos = 0
        best_score = -1.0
        lower_clean = clean.lower()

        for start in range(0, max(1, len(clean) - win + step), step):
            chunk = lower_clean[start : start + win]
            norm_chunk = normalize_for_tokens(chunk)
            chunk_toks = set(norm_chunk.split())
            score = float(len(chunk_toks & query_terms))
            for y in years:
                if y in chunk:
                    score += 3.0
            for ph in phrases:
                if ph in norm_chunk:
                    score += 4.0
            if score > best_score:
                best_score = score
                best_pos = start

        # Snap start/end to word boundaries
        s_idx = best_pos
        if s_idx > 0:
            sp = clean.find(" ", s_idx)
            if sp != -1 and sp - s_idx < 25:
                s_idx = sp + 1
        e_idx = min(len(clean), s_idx + max_len)
        if e_idx < len(clean):
            sp = clean.rfind(" ", s_idx, e_idx)
            if sp > s_idx + max_len // 2:
                e_idx = sp
        snippet = clean[s_idx:e_idx].strip()
        if s_idx > 0:
            snippet = "..." + snippet
        if e_idx < len(clean):
            snippet = snippet + "..."
        return snippet

    def search(
        self,
        query_text: str,
        top_k: int = 5,
        chapter_filter: int | None = None,
        congress_hints: list[str] | None = None,
    ) -> list[dict[str, Any]]:
        q_toks = tokenize(query_text, drop_stopwords=True)
        q_tf = Counter(q_toks)
        q_terms = set(q_toks)
        q_norm = normalize_for_tokens(query_text)
        q_years = extract_years(query_text)
        q_phrases = [ph for ph in KEY_PHRASES if ph in q_norm]
        if congress_hints is None:
            congress_hints = extract_congress_tags(query_text)

        k1 = 1.5
        b = 0.75
        scored: list[tuple[float, dict[str, Any]]] = []

        for doc in self.docs:
            if chapter_filter is not None and doc["chapter"] != chapter_filter:
                continue

            score = 0.0
            dl = doc["len"] or 1
            tf_map = doc["tf"]
            for term, q_count in q_tf.items():
                tf = tf_map.get(term, 0)
                if tf == 0:
                    continue
                idf = self._bm25_idf(term)
                denom = tf + k1 * (1.0 - b + b * dl / self.avgdl)
                bm25 = idf * (tf * (k1 + 1.0)) / denom
                score += bm25 * min(2.0, 1.0 + 0.25 * (q_count - 1))

            # Boost for matching years
            matched_years = q_years & doc["years"]
            if matched_years:
                score += 4.0 * len(matched_years)

            # Boost for matching key historical phrases / documents / campaigns
            doc_norm = doc["norm_text"]
            for ph in q_phrases:
                if ph in doc_norm:
                    score += 5.5

            # Boost for congress tag page ranges & explicit Roman numeral match
            pp = doc["printed_page"]
            for tag in congress_hints:
                roman = tag.split("-")[1].lower()
                p_range = CONGRESS_PAGE_RANGES.get(tag)
                if p_range and p_range[0] <= pp <= p_range[1]:
                    score += 6.0
                if f"đại hội {roman}" in doc_norm or f"lần thứ {roman}" in doc_norm or f"khóa {roman}" in doc_norm:
                    score += 3.5

            if score > 0:
                scored.append((score, doc))

        scored.sort(key=lambda x: (-x[0], x[1]["printed_page"]))
        results = []
        for score, doc in scored[:top_k]:
            snippet = self._extract_snippet(doc["text"], q_terms, q_phrases, q_years, max_len=400)
            results.append(
                {
                    "printed_page": doc["printed_page"],
                    "pdf_page": doc["pdf_page"],
                    "chapter": doc["chapter"],
                    "score": round(score, 3),
                    "matched_snippet": snippet,
                }
            )
        return results


def parse_page_spec(spec: str) -> list[int]:
    pages: list[int] = []
    for part in spec.split(","):
        part = part.strip()
        if not part:
            continue
        if "-" in part:
            a, b = part.split("-", 1)
            start, end = int(a.strip()), int(b.strip())
            pages.extend(range(start, end + 1))
        else:
            pages.append(int(part))
    return pages


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    parser = argparse.ArgumentParser(
        description="Search or inspect printed pages of the 2021 Vietnamese Communist Party History textbook."
    )
    parser.add_argument("--query", "-q", type=str, help="Keyword or question text to search with BM25.")
    parser.add_argument("--page", "-p", type=str, help="Printed page number or range (e.g. 256 or 256-258).")
    parser.add_argument("--top", "-k", type=int, default=5, help="Number of top search hits (default: 5).")
    parser.add_argument("--chapter", "-c", type=int, choices=[0, 1, 2, 3], help="Filter search to ChapterId 0..3.")
    parser.add_argument("--include-toc", action="store_true", help="Include pages 435-439 (references & TOC) in search.")
    parser.add_argument("--full", action="store_true", help="Print full page text for search results.")
    parser.add_argument("--json", action="store_true", help="Output JSON.")
    args = parser.parse_args()

    if not args.query and not args.page:
        parser.error("Provide either --query or --page.")

    index = TextbookIndex(include_toc=args.include_toc)

    if args.page:
        pages = parse_page_spec(args.page)
        out = []
        for pno in pages:
            rec = index.get_page(pno)
            if not rec:
                print(f"[WARN] Printed page {pno} not found (valid range: 11..439).", file=sys.stderr)
                continue
            out.append(
                {
                    "printed_page": rec["printed_page"],
                    "pdf_page": rec["pdf_page"],
                    "chapter": rec["chapter"],
                    "image_path": rec["image_path"],
                    "text": rec["text"],
                }
            )
        if args.json:
            print(json.dumps(out, ensure_ascii=False, indent=2))
        else:
            for item in out:
                print(
                    f"=== TRANG IN {item['printed_page']} | PDF tr. {item['pdf_page']} "
                    f"| Chương {item['chapter']} | {item['image_path']} ==="
                )
                print(item["text"])
                print()
        return

    hits = index.search(args.query, top_k=args.top, chapter_filter=args.chapter)
    if args.full:
        for h in hits:
            page_rec = index.get_page(h["printed_page"])
            if page_rec:
                h["full_text"] = page_rec["text"]

    if args.json:
        print(json.dumps(hits, ensure_ascii=False, indent=2))
    else:
        if not hits:
            print("Không tìm thấy trang sách phù hợp.")
            return
        for i, h in enumerate(hits, 1):
            print(
                f"[{i}] tr. {h['printed_page']} (PDF tr. {h['pdf_page']}, Chương {h['chapter']}) "
                f"| score={h['score']}"
            )
            print(f"    Snippet: {h['matched_snippet']}")
            if args.full and "full_text" in h:
                print("    --- FULL TEXT ---")
                print(h["full_text"])
            print()


if __name__ == "__main__":
    main()
