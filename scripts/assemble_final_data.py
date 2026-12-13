#!/usr/bin/env python3
"""Gộp dữ liệu trắc nghiệm đã kiểm chứng (shard_1..4) và bộ đề KMA ra public/data/."""

from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

ROOT_DIR = Path(__file__).resolve().parent.parent
VERIFIED_DIR = ROOT_DIR / "data" / "verified"
WORK_DIR = ROOT_DIR / "data" / "work"
PUBLIC_DATA_DIR = ROOT_DIR / "public" / "data"

SHARD_FILES = [
    VERIFIED_DIR / "shard_1.json",
    VERIFIED_DIR / "shard_2.json",
    VERIFIED_DIR / "shard_3.json",
    VERIFIED_DIR / "shard_4.json",
]
EXAM_SKELETON_FILE = WORK_DIR / "exam_sets_skeleton.json"

OUT_QUESTIONS_FILE = PUBLIC_DATA_DIR / "questions.json"
OUT_EXAM_SETS_FILE = PUBLIC_DATA_DIR / "exam_sets.json"

VALID_EXAM_TYPES = {"cuoi-ky", "giua-ky", "ngan-hang"}
VALID_EXAM_IDS = {"at20-2025", "thay-cuong", "at17", "ct8", "kthp-2020-2021", "bank-238"}


def parse_question_num(qid: str) -> int:
    match = re.fullmatch(r"Q(\d+)", qid)
    if not match:
        raise ValueError(f"ID câu hỏi không hợp lệ: {qid!r}")
    return int(match.group(1))


def assemble_questions() -> list[dict[str, Any]]:
    merged: list[dict[str, Any]] = []
    seen_ids: set[str] = set()

    for shard_path in SHARD_FILES:
        if not shard_path.exists():
            raise FileNotFoundError(f"Không tìm thấy shard: {shard_path}")
        with shard_path.open("r", encoding="utf-8") as f:
            items = json.load(f)
        if not isinstance(items, list):
            raise TypeError(f"{shard_path} phải chứa JSON array.")
        for item in items:
            qid = item.get("id")
            if not isinstance(qid, str):
                raise ValueError(f"Thiếu ID hợp lệ trong {shard_path}: {item}")
            if qid in seen_ids:
                raise ValueError(f"Phát hiện ID trùng lặp khi gộp shards: {qid}")
            seen_ids.add(qid)
            merged.append(item)

    merged.sort(key=lambda q: parse_question_num(q["id"]))

    expected_ids = [f"Q{i:03d}" for i in range(1, len(merged) + 1)]
    actual_ids = [q["id"] for q in merged]
    if actual_ids != expected_ids:
        missing = sorted(set(expected_ids) - set(actual_ids))
        extra = sorted(set(actual_ids) - set(expected_ids))
        raise ValueError(f"Chuỗi ID không liên tục Q001..Q{len(merged):03d}. Thiếu={missing}, Thừa={extra}")

    PUBLIC_DATA_DIR.mkdir(parents=True, exist_ok=True)
    with OUT_QUESTIONS_FILE.open("w", encoding="utf-8") as f:
        json.dump(merged, f, ensure_ascii=False, indent=2)
        f.write("\n")

    return merged


def assemble_exam_sets(valid_question_ids: set[str]) -> list[dict[str, Any]]:
    if not EXAM_SKELETON_FILE.exists():
        raise FileNotFoundError(f"Không tìm thấy skeleton bộ đề: {EXAM_SKELETON_FILE}")

    with EXAM_SKELETON_FILE.open("r", encoding="utf-8") as f:
        exam_sets = json.load(f)

    if not isinstance(exam_sets, list) or not exam_sets:
        raise ValueError("exam_sets_skeleton.json phải là JSON array không rỗng.")

    seen_exam_ids: set[str] = set()
    cleaned_sets: list[dict[str, Any]] = []

    for idx, exam in enumerate(exam_sets):
        if not isinstance(exam, dict):
            raise TypeError(f"ExamSet #{idx} không phải object.")

        eid = exam.get("id")
        if eid not in VALID_EXAM_IDS:
            raise ValueError(f"ExamSet id không nằm trong ExamSourceId: {eid!r}")
        if eid in seen_exam_ids:
            raise ValueError(f"Trùng ExamSet id: {eid!r}")
        seen_exam_ids.add(eid)

        for req_str in ("title", "shortName", "description"):
            val = exam.get(req_str)
            if not isinstance(val, str) or not val.strip():
                raise ValueError(f"ExamSet {eid} thiếu/rỗng trường {req_str!r}")

        duration = exam.get("durationMinutes")
        if not isinstance(duration, int) or duration <= 0:
            raise ValueError(f"ExamSet {eid} có durationMinutes không hợp lệ: {duration!r}")

        exam_type = exam.get("examType")
        if exam_type not in VALID_EXAM_TYPES:
            raise ValueError(f"ExamSet {eid} có examType không hợp lệ: {exam_type!r}")

        qids = exam.get("questionIds")
        if not isinstance(qids, list) or not qids:
            raise ValueError(f"ExamSet {eid} có questionIds rỗng hoặc sai kiểu.")

        missing_qids = [qid for qid in qids if qid not in valid_question_ids]
        if missing_qids:
            raise ValueError(f"ExamSet {eid} tham chiếu questionId không tồn tại: {missing_qids}")

        if len(set(qids)) != len(qids):
            raise ValueError(f"ExamSet {eid} có questionId bị lặp bên trong chính bộ đề.")

        ordered_exam: dict[str, Any] = {
            "id": eid,
            "title": exam["title"].strip(),
            "shortName": exam["shortName"].strip(),
            "description": exam["description"].strip(),
            "durationMinutes": duration,
            "examType": exam_type,
        }
        if "year" in exam and exam["year"] is not None:
            if not isinstance(exam["year"], str):
                raise TypeError(f"ExamSet {eid} có year không phải string.")
            ordered_exam["year"] = exam["year"].strip()
        if "badge" in exam and exam["badge"] is not None:
            if not isinstance(exam["badge"], str):
                raise TypeError(f"ExamSet {eid} có badge không phải string.")
            ordered_exam["badge"] = exam["badge"].strip()
        ordered_exam["questionIds"] = qids

        cleaned_sets.append(ordered_exam)

    with OUT_EXAM_SETS_FILE.open("w", encoding="utf-8") as f:
        json.dump(cleaned_sets, f, ensure_ascii=False, indent=2)
        f.write("\n")

    return cleaned_sets


def main() -> None:
    questions = assemble_questions()
    valid_qids = {q["id"] for q in questions}
    exam_sets = assemble_exam_sets(valid_qids)

    verified_count = sum(1 for q in questions if q.get("citation", {}).get("status") == "verified")
    needs_ver_count = len(questions) - verified_count

    print(f"[OK] Đã xuất {OUT_QUESTIONS_FILE.relative_to(ROOT_DIR)}: {len(questions)} câu hỏi "
          f"(verified={verified_count}, needs_verification={needs_ver_count})")
    print(f"[OK] Đã xuất {OUT_EXAM_SETS_FILE.relative_to(ROOT_DIR)}: {len(exam_sets)} bộ đề:")
    for es in exam_sets:
        print(f"     - {es['id']}: {len(es['questionIds'])} câu ({es['examType']}, {es['durationMinutes']} phút)")


if __name__ == "__main__":
    main()
