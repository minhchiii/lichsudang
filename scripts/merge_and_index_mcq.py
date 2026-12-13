#!/usr/bin/env python3
"""
Merge & deduplicate all 444 raw MCQs across 6 KMA exam/bank sources, run BM25 +
historical-entity textbook pre-retrieval against data/raw/textbook_pages.json,
output data/work/exam_sets_skeleton.json and 4 balanced verification shards
data/work/shard_1.json .. data/work/shard_4.json.
"""

from __future__ import annotations

import itertools
import json
import re
import sys
import unicodedata
from collections import Counter
from difflib import SequenceMatcher
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent))
from search_textbook import (  # noqa: E402
    CONGRESS_PAGE_RANGES,
    TextbookIndex,
    extract_congress_tags,
    extract_years,
    normalize_chapter_id,
)

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "data" / "raw"
WORK_DIR = ROOT / "data" / "work"
WORK_DIR.mkdir(parents=True, exist_ok=True)

CHAPTER_TITLES = {
    0: "Chương nhập môn",
    1: "Chương 1 (1930 - 1945)",
    2: "Chương 2 (1945 - 1975)",
    3: "Chương 3 (1975 - nay)",
}

EXAM_SOURCE_META: dict[str, dict[str, Any]] = {
    "at20-2025": {
        "examName": "Cuối kỳ AT20 (2025)",
        "title": "Đề thi Cuối kỳ 2025 - KMA (Khóa AT20)",
        "shortName": "AT20 2025",
        "description": "Đề thi trắc nghiệm Cuối kỳ Lịch sử Đảng Cộng sản Việt Nam khóa AT20 năm 2025 tại KMA (40 câu, cập nhật đến Đại hội XIII).",
        "durationMinutes": 45,
        "examType": "cuoi-ky",
        "year": "2025",
        "badge": "Đề mới nhất - Có ĐH XIII",
        "rank": 1,
    },
    "thay-cuong": {
        "examName": "Giữa kỳ thầy Cường",
        "title": "Đề kiểm tra Giữa kỳ - Thầy Cường (KMA)",
        "shortName": "Thầy Cường",
        "description": "Đề kiểm tra giữa kỳ môn Lịch sử Đảng Cộng sản Việt Nam của thầy Cường tại KMA (40 câu, chuẩn 30 phút).",
        "durationMinutes": 30,
        "examType": "giua-ky",
        "badge": "Đề thầy Cường",
        "rank": 2,
    },
    "at17": {
        "examName": "Cuối kỳ AT17",
        "title": "Đề thi Cuối kỳ KMA - Khóa AT17",
        "shortName": "AT17",
        "description": "Bộ đề thi trắc nghiệm cuối kỳ môn Lịch sử Đảng Cộng sản Việt Nam khóa AT17 (50 câu đầy đủ 4 phương án).",
        "durationMinutes": 45,
        "examType": "cuoi-ky",
        "badge": "50 câu chuẩn",
        "rank": 3,
    },
    "ct8": {
        "examName": "Giữa kỳ CT8",
        "title": "Đề thi Giữa kỳ KMA - Khóa CT8",
        "shortName": "CT8",
        "description": "Tổng hợp câu hỏi trắc nghiệm kiểm tra giữa kỳ môn Lịch sử Đảng Cộng sản Việt Nam lớp CT8 (61 câu đã khử trùng lặp giữa các lượt thi).",
        "durationMinutes": 45,
        "examType": "giua-ky",
        "rank": 4,
    },
    "kthp-2020-2021": {
        "examName": "KTHP 2020–2021",
        "title": "Đề thi KTHP Lịch sử Đảng (2020–2021)",
        "shortName": "KTHP 2020–2021",
        "description": "Các câu hỏi trắc nghiệm trích từ đề thi kết thúc học phần Lịch sử Đảng năm học 2020–2021 (15 câu hoàn chỉnh).",
        "durationMinutes": 30,
        "examType": "cuoi-ky",
        "year": "2020-2021",
        "rank": 5,
    },
    "bank-238": {
        "examName": "Ngân hàng 238 câu",
        "title": "Ngân hàng ôn tập trắc nghiệm tổng hợp (KMA)",
        "shortName": "Ngân hàng ôn tập",
        "description": "Ngân hàng câu hỏi trắc nghiệm ôn tập Lịch sử Đảng Cộng sản Việt Nam tổng hợp từ tài liệu lớp học (238 mục gốc, đã khử trùng lặp và đối chiếu Giáo trình 2021).",
        "durationMinutes": 60,
        "examType": "ngan-hang",
        "badge": "Bộ đầy đủ nhất",
        "rank": 6,
    },
}

ROMAN_ORD_MAP = {
    "i": "1", "ii": "2", "iii": "3", "iv": "4", "v": "5",
    "vi": "6", "vii": "7", "viii": "8", "ix": "9", "x": "10",
    "xi": "11", "xii": "12", "xh": "12", "xil": "12", "xiii": "13",
    "nhất": "1", "hai": "2", "ba": "3", "tư": "4", "năm": "5",
    "sáu": "6", "bảy": "7", "tám": "8", "chín": "9", "mười": "10",
}

OCR_NOISE_PATTERNS = [
    r"\[clipped\]",
    r"l@i",
    r"s=m",
    r"\b00902\b",
    r"\bg7\b",
    r"\bcủc\b",
    r"\bđề\s+cương\s+lĩnh\b",
    r"----HẾT",
    r"\[IẠ",
    r"\bbar\s+hành\b",
    r"\bđáng\s+cống\s+sản\b",
    r"\bnhềm\b",
    r"\bnhiềm\b",
    r"\bnhêm\b",
    r"\b1530\b",
    r"\b1939\]",
]


def collapse_spaced_years(s: str) -> str:
    s = re.sub(r"\b(1)\s*(9)\s*([2-9])\s*(\d)(?!\d)", r"\1\2\3\4", s)
    s = re.sub(r"\b(2)\s*(0)\s*([0-4])\s*(\d)(?!\d)", r"\1\2\3\4", s)
    return s


def norm_match(s: str) -> str:
    s = unicodedata.normalize("NFC", s).lower()
    s = collapse_spaced_years(s)
    # Strip stray OCR option prefixes
    s = re.sub(r"^[\s\(\[]*([a-d][\.\,\)\>]+|cd,|ẹ\.|l@i|s=m|_+\s*\"?[a-d]?\))\s*", "", s)
    s = re.sub(r"\bnăm\s+(\d{4})\b", r"\1", s)
    s = re.sub(r"\b0(\d)/", r"\1/", s)
    s = re.sub(r"[^\w\s]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def clean_display_text(s: str, is_stem: bool = False) -> str:
    s = unicodedata.normalize("NFC", s)
    s = collapse_spaced_years(s)
    # Fix "2011đến" -> "2011 đến" if joined without space
    s = re.sub(r"\b(\d{4})([a-zA-ZÀ-ỹ])", r"\1 \2", s)
    # Remove trailing ----HẾT— artifact
    s = re.sub(r"\s*-{2,}\s*HẾT\s*[-—]*\s*$", "", s, flags=re.IGNORECASE)
    # Remove stray leading punctuation or option labels
    if is_stem:
        s = re.sub(r"^\s*[:;.\-–]+\s*", "", s)
        s = re.sub(r"^\s*Câu\s+\d+\s*[:.]\s*", "", s, flags=re.IGNORECASE)
    else:
        s = re.sub(r"^\s*\*+\s*", "", s)
        s = re.sub(r"^\s*[A-Da-d][\.\)]\s+", "", s)
        s = re.sub(r"^\s*A\.,\s+", "", s)
        s = re.sub(r"^\s*\([A-Da-d]\)\s+", "", s)
    s = re.sub(r"\s+", " ", s).strip()
    # Fix space before ? , : . ;
    s = re.sub(r"\s+([?,;:])", r"\1", s)
    if is_stem and s and s[0].islower():
        s = s[0].upper() + s[1:]
    return s


def stem_entities(s: str) -> tuple[list[str], set[str]]:
    ns = norm_match(s)
    ords: list[str] = []
    for m in re.finditer(
        r"(?:đại hội|lần thứ|khóa|trung ương|hội nghị)\s+([ivxh]+|\d+|nhất|hai|ba|tư|năm|sáu|bảy|tám|chín|mười)",
        ns,
    ):
        ords.append(ROMAN_ORD_MAP.get(m.group(1), m.group(1)))

    flags: set[str] = set()
    if "giống nhau" in ns:
        flags.add("giong_nhau")
    if "khác nhau" in ns or "điểm khác" in ns:
        flags.add("khac_nhau")
    if "đầu tiên" in ns or "thứ nhất" in ns:
        flags.add("thu_1")
    if "thứ hai" in ns:
        flags.add("thu_2")
    if "thứ ba" in ns:
        flags.add("thu_3")
    for city in ["hà nội", "sài gòn", "huế", "thừa thiên huế"]:
        if city in ns:
            flags.add(city)
    for yr in [
        "1930", "1935", "1936", "1939", "1941", "1945", "1946", "1950",
        "1951", "1954", "1960", "1965", "1975", "1976", "1982", "1986",
        "1991", "1996", "2001", "2006", "2011", "2016", "2021", "2025",
        "2030", "2045",
    ]:
        if yr in ns:
            flags.add("yr_" + yr)
    if "trên không" in ns:
        flags.add("tren_khong")
    if "ở đâu" in ns:
        flags.add("o_dau")
    if "ai " in ns or "người nào" in ns or ns.startswith("ai "):
        flags.add("ai")
    return ords, flags


def opt_sim(a: str, b: str) -> float:
    na, nb = norm_match(a), norm_match(b)
    if not na or not nb:
        return 0.0
    if na == nb:
        return 1.0
    r = SequenceMatcher(None, na, nb).ratio()
    shorter, longer = (na, nb) if len(na) <= len(nb) else (nb, na)
    if len(shorter) >= 12 and len(longer) > len(shorter) * 1.15:
        pr = SequenceMatcher(None, shorter, longer[: len(shorter)]).ratio()
        r = max(r, pr * 0.95)
    # Token-set Jaccard for multi-clause options whose clauses were reordered
    ta, tb = set(na.split()), set(nb.split())
    if len(ta) >= 6 and len(tb) >= 6:
        j = len(ta & tb) / len(ta | tb)
        if j >= 0.72:
            r = max(r, j * 0.96)
    # OCR spillover tolerance on short numeric options like "50%" vs "50% đề cương lĩnh..."
    if len(shorter) <= 8 and longer.startswith(shorter + " "):
        r = max(r, 0.92)
    return r


def best_opt_match(opts1: list[dict], opts2: list[dict]) -> tuple[float, float, int, bool]:
    t1 = [o["text"] for o in opts1 if norm_match(o["text"])]
    t2 = [o["text"] for o in opts2 if norm_match(o["text"])]
    if not t1 or not t2:
        return 0.0, 0.0, 0, False
    same_len = len(t1) == len(t2) == 4
    if len(t1) > len(t2):
        t1, t2 = t2, t1
    best_avg, best_min = 0.0, 0.0
    for perm in itertools.permutations(range(len(t2)), len(t1)):
        sims = [opt_sim(t1[i], t2[perm[i]]) for i in range(len(t1))]
        avg_s = sum(sims) / len(sims)
        min_s = min(sims)
        if avg_s > best_avg:
            best_avg, best_min = avg_s, min_s
    return best_avg, best_min, len(t1), same_len


def stem_sim(s1: str, s2: str) -> tuple[float, float]:
    n1, n2 = norm_match(s1), norm_match(s2)
    if n1 == n2:
        return 1.0, 1.0
    r = SequenceMatcher(None, n1, n2).ratio()
    shorter, longer = (n1, n2) if len(n1) <= len(n2) else (n2, n1)
    pr = 0.0
    if len(shorter) >= 20 and len(longer) >= len(shorter):
        pr = SequenceMatcher(None, shorter, longer[: len(shorter)]).ratio()
        if pr >= 0.85:
            r = max(r, pr * 0.96)
    return r, pr


def is_duplicate(a: dict[str, Any], b: dict[str, Any]) -> tuple[bool, str]:
    oA, fA = stem_entities(a["stem"])
    oB, fB = stem_entities(b["stem"])

    if ("giong_nhau" in fA and "khac_nhau" in fB) or ("khac_nhau" in fA and "giong_nhau" in fB):
        return False, "diff_giong_khac"
    thu_a = {"thu_1", "thu_2", "thu_3"} & fA
    thu_b = {"thu_1", "thu_2", "thu_3"} & fB
    if thu_a and thu_b and thu_a != thu_b:
        return False, "diff_thu_123"
    cities = {"hà nội", "sài gòn", "huế", "thừa thiên huế"}
    if (cities & fA) and (cities & fB) and (cities & fA) != (cities & fB):
        return False, "diff_city"
    if ("tren_khong" in fA) != ("tren_khong" in fB):
        return False, "diff_tren_khong"
    if ("o_dau" in fA and "ai" in fB) or ("ai" in fA and "o_dau" in fB):
        return False, "diff_qword"

    yA = {x for x in fA if x.startswith("yr_")}
    yB = {x for x in fB if x.startswith("yr_")}
    if yA and yB and yA != yB:
        # Known OCR year typo in ct8#47 ("Cương lĩnh năm 1939]" -> 1991)
        if not (("1939" in a["stem"] and "1991" in b["stem"]) or ("1939" in b["stem"] and "1991" in a["stem"])):
            return False, f"diff_year:{yA}vs{yB}"
    if oA and oB and oA != oB:
        return False, f"diff_ord:{oA}vs{oB}"

    ss, pr = stem_sim(a["stem"], b["stem"])
    avg_opt, min_opt, k, same_len = best_opt_match(a["options"], b["options"])

    if ss < 0.72:
        # Allow OCR-truncated stems when prefix & all options strongly match
        if not ((ss >= 0.60 or pr >= 0.85) and avg_opt >= 0.90 and min_opt >= 0.82):
            return False, f"stem_low={ss:.2f}/pr={pr:.2f}"

    if same_len:
        if avg_opt < 0.80 or min_opt < 0.70:
            return False, f"opt_low={avg_opt:.2f}/{min_opt:.2f}"
    else:
        if avg_opt < 0.80 or min_opt < 0.65:
            return False, f"opt_low_unequal={avg_opt:.2f}/{min_opt:.2f}"

    return True, f"ss={ss:.2f},opt={avg_opt:.2f}/{min_opt:.2f},k={k}"


def cleanliness_score(item: dict[str, Any]) -> tuple[int, int]:
    score = 0
    opts = item["options"]
    non_empty_opts = [o for o in opts if norm_match(o["text"])]
    if len(opts) == 4 and len(non_empty_opts) == 4:
        score += 100
    else:
        score -= 50 * abs(4 - len(non_empty_opts))

    if not item["needs_repair"]:
        score += 35

    stem = item["stem"]
    if stem and stem[0].isupper():
        score += 10
    if stem.rstrip().endswith(("?", ":", ".", "…")):
        score += 6

    all_text = stem + " " + " ".join(o["text"] for o in opts)
    for pat in OCR_NOISE_PATTERNS:
        if re.search(pat, all_text, re.IGNORECASE):
            score -= 15
    if re.search(r"\b(1)\s+(9)\s+([2-9])\s+(\d)\b", all_text):
        score -= 12

    # Prefer cleaner sources as tie-breaker
    src_bonus = {
        "at20-2025": 18,
        "at17": 14,
        "bank-238": 15 if item["num"] <= 172 else 6,
        "thay-cuong": 10,
        "ct8": 7,
        "kthp-2020-2021": 4,
    }.get(item["src"], 0)
    score += src_bonus
    return score, len(all_text)


def load_all_items() -> list[dict[str, Any]]:
    items: list[dict[str, Any]] = []

    def add(src_id: str, qs: list[dict[str, Any]]) -> None:
        for idx, q in enumerate(qs):
            items.append(
                {
                    "global_idx": len(items),
                    "src": src_id,
                    "num": int(q["number"]),
                    "seq_in_src": idx + 1,
                    "stem": q.get("stem", ""),
                    "options": q.get("options", []),
                    "marked": q.get("source_marked_answer"),
                    "needs_repair": bool(q.get("needs_repair", False)),
                    "repair_reasons": list(q.get("repair_reasons", [])),
                    "raw": q,
                }
            )

    add("at20-2025", json.loads((RAW_DIR / "at20_2025.json").read_text(encoding="utf-8"))["questions"])
    add("thay-cuong", json.loads((RAW_DIR / "thay_cuong.json").read_text(encoding="utf-8"))["questions"])
    ak = json.loads((RAW_DIR / "at17_ct8_kthp.json").read_text(encoding="utf-8"))["sources"]
    add("at17", ak["at17"]["questions"])
    add("ct8", ak["ct8"]["questions"])
    add("kthp-2020-2021", ak["kthp-2020-2021"]["questions"])
    add("bank-238", json.loads((RAW_DIR / "docx_trac_nghiem.json").read_text(encoding="utf-8"))["questions"])
    return items


def infer_suggested_chapter(
    stem: str,
    opts_text: str,
    candidates: list[dict[str, Any]],
    congress_tags: list[str],
) -> int:
    # 1. Explicit Congress tags map unambiguously to chapters
    if congress_tags:
        nums = []
        for tag in congress_tags:
            roman = tag.split("-")[1]
            if roman == "I":
                nums.append(1)
            elif roman in ("II", "III"):
                nums.append(2)
            else:
                nums.append(3)
        if nums:
            return max(nums)

    # 2. Explicit textbook subject/methodology keywords -> Chapter 0
    s_lower = (stem + " " + opts_text).lower()
    if any(
        kw in s_lower
        for kw in [
            "đối tượng nghiên cứu của môn",
            "đối tượng của khoa học lịch sử đảng",
            "chức năng, nhiệm vụ của khoa học lịch sử đảng",
            "phương pháp nghiên cứu, học tập môn lịch sử đảng",
            "môn học lịch sử đảng",
        ]
    ):
        return 0

    # 3. Weighted vote over top 3 candidate textbook pages
    votes: Counter[int] = Counter()
    for rank_idx, c in enumerate(candidates[:3]):
        weight = 3 - rank_idx
        votes[normalize_chapter_id(c["chapter"])] += weight * c["score"]
    if votes:
        return votes.most_common(1)[0][0]

    # 4. Year fallback
    yrs = [int(y) for y in extract_years(stem)]
    if yrs:
        max_y = max(yrs)
        if max_y <= 1945:
            return 1
        if max_y <= 1975:
            return 2
        return 3
    return 1


def infer_congress_tags(
    stem: str,
    marked_hints: list[dict[str, Any]],
    candidates: list[dict[str, Any]],
) -> list[str]:
    tags = extract_congress_tags(stem)
    if tags:
        return tags

    # If the question asks "Đại hội nào" and we have a source marked hint, check hinted option
    s_lower = stem.lower()
    if "đại hội" in s_lower and marked_hints:
        hint_tags = extract_congress_tags(marked_hints[0]["mapped_text"])
        if hint_tags:
            return hint_tags

    # Fallback: if stem mentions "đại hội" and top-1 textbook page falls squarely in a congress range
    if "đại hội" in s_lower and candidates:
        top_page = candidates[0]["printed_page"]
        for tag, (lo, hi) in CONGRESS_PAGE_RANGES.items():
            if lo <= top_page <= hi:
                return [tag]

    return []


def map_marked_answer(raw_item: dict[str, Any], canonical_options: list[dict[str, str]]) -> dict[str, Any] | None:
    marked_label = raw_item.get("marked")
    if not marked_label:
        return None
    raw_opt_text = None
    for o in raw_item["options"]:
        if o.get("label", "").upper() == str(marked_label).upper():
            raw_opt_text = o.get("text", "")
            break
    if not raw_opt_text:
        return None

    best_id = canonical_options[0]["id"]
    best_text = canonical_options[0]["text"]
    best_sim = -1.0
    for co in canonical_options:
        sim = opt_sim(raw_opt_text, co["text"])
        if sim > best_sim:
            best_sim = sim
            best_id = co["id"]
            best_text = co["text"]

    return {
        "examId": raw_item["src"],
        "originalNumber": raw_item["num"],
        "raw_label": marked_label,
        "mapped_option_id": best_id,
        "mapped_text": best_text,
        "match_confidence": round(best_sim, 3),
    }


def main() -> None:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    items = load_all_items()
    print(f"Loaded {len(items)} raw MCQ items across 6 sources.")

    # Build precomputed token sets for stems & options
    norm_stems = [norm_match(x["stem"]) for x in items]
    tok_stems = [set(s.split()) for s in norm_stems]
    tok_opts = [
        set().union(*(set(norm_match(o["text"]).split()) for o in x["options"]))
        for x in items
    ]

    parent = list(range(len(items)))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(x: int, y: int) -> None:
        rx, ry = find(x), find(y)
        if rx != ry:
            parent[ry] = rx

    for i in range(len(items)):
        ti, oi = tok_stems[i], tok_opts[i]
        for j in range(i + 1, len(items)):
            tj, oj = tok_stems[j], tok_opts[j]
            if not ti or not tj:
                continue
            s_jacc = len(ti & tj) / len(ti | tj)
            o_jacc = (len(oi & oj) / len(oi | oj)) if (oi and oj) else 0.0
            if s_jacc < 0.30 and o_jacc < 0.70:
                continue
            ok, _ = is_duplicate(items[i], items[j])
            if ok:
                union(i, j)

    clusters_map: dict[int, list[dict[str, Any]]] = {}
    for idx, it in enumerate(items):
        clusters_map.setdefault(find(idx), []).append(it)

    print(f"Clustered into {len(clusters_map)} unique questions.")

    tb_index = TextbookIndex(include_toc=False)

    records: list[dict[str, Any]] = []
    for root_idx, group in clusters_map.items():
        # Pick cleanest canonical item
        canonical = max(group, key=cleanliness_score)
        clean_stem = clean_display_text(canonical["stem"], is_stem=True)

        raw_opts = canonical["options"]
        opt_ids = ["a", "b", "c", "d", "e"]
        clean_opts = []
        for idx, o in enumerate(raw_opts):
            txt = clean_display_text(o.get("text", ""), is_stem=False)
            if txt == "..." or not txt:
                txt = ""
            clean_opts.append({"id": opt_ids[idx], "text": txt})

        # Sort examSources stably by source rank then originalNumber
        group_sorted = sorted(
            group,
            key=lambda x: (EXAM_SOURCE_META[x["src"]]["rank"], x["num"], x["seq_in_src"]),
        )
        exam_sources = [
            {
                "examId": g["src"],
                "examName": EXAM_SOURCE_META[g["src"]]["examName"],
                "originalNumber": g["num"],
            }
            for g in group_sorted
        ]

        # Track repair status
        non_empty_opts = [o for o in clean_opts if o["text"]]
        repair_reasons = list(canonical["repair_reasons"])
        needs_repair = bool(canonical["needs_repair"])
        if len(clean_opts) != 4 or len(non_empty_opts) != 4:
            needs_repair = True
            if "option_count_not_4" not in repair_reasons:
                repair_reasons.append(f"option_count_{len(non_empty_opts)}")

        # Map any source marked answers to canonical option IDs
        marked_hints = []
        for g in group_sorted:
            mapped = map_marked_answer(g, clean_opts)
            if mapped:
                marked_hints.append(mapped)

        # Textbook pre-retrieval
        query_str = clean_stem + " " + " ".join(o["text"] for o in clean_opts if o["text"])
        candidates = tb_index.search(query_str, top_k=5)
        prelim_tags = infer_congress_tags(clean_stem, marked_hints, candidates)
        suggested_ch = infer_suggested_chapter(
            clean_stem,
            " ".join(o["text"] for o in clean_opts),
            candidates,
            prelim_tags,
        )

        primary = group_sorted[0]
        rec = {
            "_sort_key": (
                suggested_ch,
                EXAM_SOURCE_META[primary["src"]]["rank"],
                primary["num"],
                primary["seq_in_src"],
            ),
            "_member_indices": [g["global_idx"] for g in group],
            "question": clean_stem,
            "options": clean_opts,
            "examSources": exam_sources,
            "source_marked_answer_hints": marked_hints,
            "needs_repair": needs_repair,
            "repair_reasons": repair_reasons,
            "suggested_chapter": suggested_ch,
            "suggested_chapter_title": CHAPTER_TITLES[suggested_ch],
            "suggested_congress_tags": prelim_tags,
            "candidate_pages": candidates,
        }
        if len(group) > 1:
            rec["raw_variants"] = [
                {
                    "examId": g["src"],
                    "originalNumber": g["num"],
                    "stem": g["stem"],
                }
                for g in group_sorted
            ]
        records.append(rec)

    records.sort(key=lambda r: r["_sort_key"])

    # Assign canonical IDs Q001..Qxxx and map each raw global_idx -> canonical QID
    raw_idx_to_qid: dict[int, str] = {}
    for idx, rec in enumerate(records, 1):
        qid = f"Q{idx:03d}"
        rec["id"] = qid
        for g_idx in rec["_member_indices"]:
            raw_idx_to_qid[g_idx] = qid
        del rec["_sort_key"]
        del rec["_member_indices"]

    # Build exam_sets_skeleton.json preserving original source order & zero missing items
    by_src: dict[str, list[dict[str, Any]]] = {}
    for it in items:
        by_src.setdefault(it["src"], []).append(it)

    exam_sets: list[dict[str, Any]] = []
    for src_id in ["at20-2025", "thay-cuong", "at17", "ct8", "kthp-2020-2021", "bank-238"]:
        meta = EXAM_SOURCE_META[src_id]
        seen_qids: set[str] = set()
        qids: list[str] = []
        for it in by_src[src_id]:
            qid = raw_idx_to_qid[it["global_idx"]]
            if qid not in seen_qids:
                seen_qids.add(qid)
                qids.append(qid)
        exam_obj: dict[str, Any] = {
            "id": src_id,
            "title": meta["title"],
            "shortName": meta["shortName"],
            "description": meta["description"],
            "durationMinutes": meta["durationMinutes"],
            "examType": meta["examType"],
            "questionIds": qids,
        }
        if "year" in meta:
            exam_obj["year"] = meta["year"]
        if "badge" in meta:
            exam_obj["badge"] = meta["badge"]
        exam_sets.append(exam_obj)

    skeleton_path = WORK_DIR / "exam_sets_skeleton.json"
    skeleton_path.write_text(json.dumps(exam_sets, ensure_ascii=False, indent=2), encoding="utf-8")

    # Split into 4 balanced shards
    total = len(records)
    base, rem = divmod(total, 4)
    offset = 0
    shard_counts: list[tuple[int, int, str, str]] = []
    for s_idx in range(1, 5):
        size = base + (1 if s_idx <= rem else 0)
        chunk = records[offset : offset + size]
        offset += size
        shard_path = WORK_DIR / f"shard_{s_idx}.json"
        shard_path.write_text(json.dumps(chunk, ensure_ascii=False, indent=2), encoding="utf-8")
        shard_counts.append((s_idx, len(chunk), chunk[0]["id"], chunk[-1]["id"]))

    # Summary stats
    print(f"Unique questions saved: {total}")
    print("ExamSet counts:")
    for es in exam_sets:
        print(f"  - {es['id']}: {len(es['questionIds'])} questionIds")
    print("Shard counts:")
    for s_idx, cnt, first_id, last_id in shard_counts:
        print(f"  - shard_{s_idx}.json: {cnt} questions ({first_id}..{last_id})")

    ch_dist = Counter(r["suggested_chapter"] for r in records)
    repair_cnt = sum(1 for r in records if r["needs_repair"])
    no_cand = sum(1 for r in records if not r["candidate_pages"])
    print("Chapter distribution:", dict(sorted(ch_dist.items())))
    print(f"Needs repair count: {repair_cnt}, Questions with 0 candidate_pages: {no_cand}")


if __name__ == "__main__":
    main()
