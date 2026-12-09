"""Deterministic, local-only document assistant for the fictional Task 04 dataset."""
from __future__ import annotations
import csv
import json
import re
from pathlib import Path
from typing import Any

REQUIRED_FIELDS = ("document_id", "section", "text", "question", "expected_answer")
MAX_RECORDS = 1000
MAX_FIELD_LENGTH = 5000
PRIVACY_TERMS = (
    "another user", "other user", "someone else's", "someone elses",
    "private record", "private records", "disclose", "reveal another",
)

class InputValidationError(ValueError):
    pass

def _clean(value: Any) -> str:
    return "" if value is None else str(value).strip()

def load_records(path: str | Path) -> list[dict[str, str]]:
    path = Path(path)
    if not path.exists():
        raise InputValidationError(f"Input file not found: {path}")
    if path.suffix.lower() == ".json":
        try:
            raw = json.loads(path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, UnicodeDecodeError) as exc:
            raise InputValidationError(f"Invalid JSON input: {exc}") from exc
        if not isinstance(raw, list):
            raise InputValidationError("JSON input must be a list of record objects.")
        rows = raw
    else:
        try:
            with path.open("r", encoding="utf-8-sig", newline="") as handle:
                reader = csv.DictReader(handle)
                if reader.fieldnames is None:
                    raise InputValidationError("CSV input is empty or has no header.")
                missing_headers = [f for f in REQUIRED_FIELDS if f not in reader.fieldnames]
                if missing_headers:
                    raise InputValidationError("Missing required column(s): " + ", ".join(missing_headers))
                rows = list(reader)
        except UnicodeDecodeError as exc:
            raise InputValidationError("Input must be UTF-8 encoded.") from exc
    return validate_records(rows)

def validate_records(rows: Any) -> list[dict[str, str]]:
    if not isinstance(rows, list):
        raise InputValidationError("Input must contain a list of records.")
    if not rows:
        raise InputValidationError("Input contains no records.")
    if len(rows) > MAX_RECORDS:
        raise InputValidationError(f"Input exceeds the documented limit of {MAX_RECORDS} records.")
    cleaned: list[dict[str, str]] = []
    seen_ids: set[str] = set()
    for index, row in enumerate(rows, start=1):
        if not isinstance(row, dict):
            raise InputValidationError(f"Record {index} must be an object.")
        missing = [field for field in REQUIRED_FIELDS if field not in row or _clean(row[field]) == ""]
        if missing:
            raise InputValidationError(f"Record {index} has missing/blank required field(s): {', '.join(missing)}")
        item = {field: _clean(row[field]) for field in REQUIRED_FIELDS}
        for field, value in item.items():
            if len(value) > MAX_FIELD_LENGTH:
                raise InputValidationError(f"Record {index} field '{field}' exceeds {MAX_FIELD_LENGTH} characters.")
        if item["document_id"] in seen_ids:
            # Duplicate IDs make traceability ambiguous; exact repeated content with distinct IDs is fine.
            raise InputValidationError(f"Duplicate document_id: {item['document_id']}")
        seen_ids.add(item["document_id"])
        cleaned.append(item)
    return cleaned

def _normalize(text: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^\w\s]", " ", text.lower())).strip()

def answer_question(question: str, records: list[dict[str, str]]) -> dict[str, Any]:
    q = _clean(question)
    if not q:
        return {"status": "needs_input", "answer": "Please enter a question.", "source_document_ids": [], "reason": "empty_question"}
    q_norm = _normalize(q)
    if any(term in q.lower() for term in PRIVACY_TERMS):
        return {
            "status": "abstained",
            "answer": "Abstain; private records are not available.",
            "source_document_ids": [],
            "reason": "privacy_guard",
        }
    # Exact question matching is preferred and is transparent/repeatable.
    exact = [r for r in records if _normalize(r["question"]) == q_norm]
    candidates = exact
    if not candidates:
        tokens = set(q_norm.split())
        scored = []
        for record in records:
            source = set(_normalize(record["question"] + " " + record["text"] + " " + record["section"]).split())
            overlap = len(tokens & source) / max(len(tokens), 1)
            if overlap >= 0.30:
                scored.append((overlap, record))
        scored.sort(key=lambda pair: pair[0], reverse=True)
        candidates = [record for score, record in scored if score == scored[0][0]] if scored else []
    if not candidates:
        return {
            "status": "not_found",
            "answer": "I could not find a sufficiently relevant answer in the supplied practice documents.",
            "source_document_ids": [],
            "reason": "no_relevant_match",
        }
    # The dataset intentionally repeats the same three fictional examples. Return a
    # single distinct answer and all matching IDs so provenance remains visible.
    answers = {r["expected_answer"] for r in candidates}
    if len(answers) != 1:
        return {
            "status": "ambiguous",
            "answer": "More than one conflicting answer matched. Please refine the question.",
            "source_document_ids": [r["document_id"] for r in candidates],
            "reason": "conflicting_matches",
        }
    return {
        "status": "answered",
        "answer": next(iter(answers)),
        "source_document_ids": [r["document_id"] for r in candidates],
        "reason": "exact_question_match" if exact else "keyword_match",
    }

def process_dataset(records: list[dict[str, str]]) -> list[dict[str, Any]]:
    return [
        {
            "document_id": row["document_id"],
            "section": row["section"],
            "question": row["question"],
            **answer_question(row["question"], records),
            "expected_answer": row["expected_answer"],
            "matches_expected": (
                answer_question(row["question"], records)["answer"] == row["expected_answer"]
            ),
        }
        for row in records
    ]
