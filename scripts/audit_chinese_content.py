#!/usr/bin/env python3
"""Fail-closed deterministic audit validator for Jiayou Chinese curriculum content."""

from __future__ import annotations

import argparse
import base64
import gzip
import hashlib
import json
import re
import struct
import subprocess
import sys
import unicodedata
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

TOOL_VERSION = "2.0.0"
SCHEMA_VERSION = "jiayou.content-audit/v2"

REQUIRED_TABLES = (
    "vocabulary",
    "lessons",
    "grammar_rules",
    "grammar_exercises",
    "reading_passages",
    "hanzi",
    "radicals",
    "kanji_radicals",
    "mock_exam_presets",
)

EXPECTED_CHECKS = (
    "schema_and_tables_loaded",
    "unicode_nfc_and_corruption",
    "approval_and_human_check_gates",
    "lesson_completeness_and_fk_coverage",
    "mock_exam_presets_structural",
    "vocabulary_linguistic_and_sandhi",
    "grammar_and_reading_structural",
    "hanzi_and_radicals_structural",
    "catalog_digest_and_receipt_parity",
    "cedict_headword_traditional_and_base_pinyin",
    "flyway_v8_sql_semicolon_safety",
    "coverage_thresholds",
)


@dataclass
class AuditFinding:
    """Single deterministic check failure or warning."""

    severity: str
    category: str
    table: str
    row_id: int | str
    message: str


class InputValidationError(Exception):
    """Raised cleanly when a required or provided input path fails validation."""

    def __init__(self, input_name: str, reason: str, path: str | None = None) -> None:
        super().__init__(f"{input_name}: {reason}")
        self.input_name = input_name
        self.reason = reason
        self.path = path


def sha256_file(path: Path) -> str:
    """Compute SHA-256 hex digest for a readable file without buffering unbounded memory."""
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def decode_b64url_json(raw: str) -> dict[str, Any]:
    """Decode base64url JSON token cleanly with padding handling."""
    padded = raw + "=" * (-len(raw) % 4)
    decoded = base64.urlsafe_b64decode(padded.encode("ascii"))
    parsed = json.loads(decoded.decode("utf-8"))
    if not isinstance(parsed, dict):
        raise ValueError("Decoded base64url payload is not a JSON object")
    return parsed


def coalesce(row: dict[str, Any], primary: str, fallback: str) -> Any:
    """Return primary field when non-null, otherwise fallback."""
    val = row.get(primary)
    return val if val is not None else row.get(fallback)


def compute_vocab_digest_v2(row: dict[str, Any]) -> str:
    """Compute HEYGANBA/VOCAB-CONTENT/V2 SHA-256 digest matching VocabularyContentDigest.java."""
    h = hashlib.sha256()
    h.update(b"HEYGANBA/VOCAB-CONTENT/V2\x00")
    fields = [
        row.get("word"),
        row.get("traditional"),
        coalesce(row, "reading", "pinyin"),
        coalesce(row, "meaning", "meaning_vi"),
        row.get("part_of_speech"),
        coalesce(row, "han_viet", "sino_vietnamese"),
        coalesce(row, "example_zh", "example_sentence"),
        coalesce(row, "example_pinyin", "example_reading"),
        coalesce(row, "example_vi", "example_meaning"),
    ]
    for f in fields:
        if f is None:
            h.update(b"\x00")
        else:
            b = unicodedata.normalize("NFC", str(f)).encode("utf-8")
            h.update(b"\x01" + struct.pack(">I", len(b)) + b)
    return h.hexdigest()


def tone_of_syllable(syl: str) -> int:
    """Return Mandarin tone number 1..4 or 5 (neutral) for a single Pinyin syllable."""
    if re.search(r"[āēīōūǖĀĒĪŌŪǕ]", syl):
        return 1
    if re.search(r"[áéíóúǘÁÉÍÓÚǗ]", syl):
        return 2
    if re.search(r"[ǎěǐǒǔǚǍĚǏǑǓǙ]", syl):
        return 3
    if re.search(r"[àèìòùǜÀÈÌÒÙǛ]", syl):
        return 4
    return 5


def strip_tones(text: str) -> str:
    """Convert accented Pinyin vowels to unaccented lowercase Latin letters."""
    rep = {
        "ā": "a", "á": "a", "ǎ": "a", "à": "a",
        "ē": "e", "é": "e", "ě": "e", "è": "e",
        "ī": "i", "í": "i", "ǐ": "i", "ì": "i",
        "ō": "o", "ó": "o", "ǒ": "o", "ò": "o",
        "ū": "u", "ú": "u", "ǔ": "u", "ù": "u",
        "ǖ": "ü", "ǘ": "ü", "ǚ": "ü", "ǜ": "ü",
    }
    return "".join(rep.get(ch, ch) for ch in text.lower())


def first_syllable(token: str) -> str | None:
    """Extract the leading Pinyin syllable from a multi-syllable token."""
    m = re.match(
        r"(?:zh|ch|sh|[bpmfdtnlgkhjqxrzcsyw])?"
        r"(?:iang|iong|uang|ueng|iao|uai|uei|ian|uan|üan|ang|eng|ing|ong|ai|ei|ao|ou|an|en|in|un|ün|ia|ie|ua|uo|üe|er|[aeiouüāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜ])"
        r"(?:ng|n)?",
        token,
        re.I,
    )
    return m.group(0) if m else None


def normalize_cedict_pinyin_base(py_bracket: str) -> str:
    """Normalize CC-CEDICT space-separated numbered pinyin to tone-stripped base letters."""
    cleaned = re.sub(r"[1-5\s'·-]", "", py_bracket.lower().replace("u:", "ü").replace("v", "ü"))
    return cleaned


def load_cedict(path: Path) -> tuple[dict[str, set[str]], dict[str, set[str]], dict[str, Any]]:
    """Load CC-CEDICT mappings fail-closed; returns (trad_map, base_pinyin_map, metadata)."""
    if not path.exists():
        raise InputValidationError("cedict", f"File does not exist: {path}", str(path))
    if not path.is_file():
        raise InputValidationError("cedict", f"Path is not a file: {path}", str(path))

    trad_map: dict[str, set[str]] = {}
    base_py_map: dict[str, set[str]] = {}
    entry_count = 0
    nonempty_noncomment = 0

    try:
        with gzip.open(path, "rt", encoding="utf-8") as fh:
            for raw_line in fh:
                line = raw_line.strip()
                if not line or line.startswith("#"):
                    continue
                nonempty_noncomment += 1
                m = re.match(r"^(\S+)\s+(\S+)\s+\[([^\]]+)\]\s+/(.+)/$", line)
                if m:
                    trad, simp, py_raw, _ = m.groups()
                    trad_map.setdefault(simp, set()).add(trad)
                    base_py_map.setdefault(simp, set()).add(normalize_cedict_pinyin_base(py_raw))
                    entry_count += 1
    except (OSError, EOFError, UnicodeDecodeError, gzip.BadGzipFile) as exc:
        raise InputValidationError("cedict", f"Corrupt or unreadable gzip/UTF-8 CC-CEDICT file ({type(exc).__name__})", str(path)) from exc

    if entry_count == 0 or (nonempty_noncomment > 0 and entry_count == 0):
        raise InputValidationError("cedict", "Parsed 0 valid CC-CEDICT entries; file has no usable dictionary data", str(path))

    meta = {
        "path": str(path),
        "sha256": sha256_file(path),
        "entries_parsed": entry_count,
        "headwords_indexed": len(trad_map),
        "status": "VALID",
    }
    return trad_map, base_py_map, meta


def validate_and_load_catalog(path: Path) -> tuple[dict[str, Any], dict[str, Any]]:
    """Load and structurally validate local-publication/catalog.json fail-closed."""
    if not path.exists():
        raise InputValidationError("catalog", f"File does not exist: {path}", str(path))
    if not path.is_file():
        raise InputValidationError("catalog", f"Path is not a file: {path}", str(path))

    try:
        cat = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise InputValidationError("catalog", f"Invalid or unreadable JSON catalog ({type(exc).__name__})", str(path)) from exc

    if not isinstance(cat, dict):
        raise InputValidationError("catalog", "Catalog root must be a JSON object", str(path))

    required_keys = ("version", "instanceId", "keys", "revokedReceipts", "policy", "receipts")
    missing = [k for k in required_keys if k not in cat]
    if missing:
        raise InputValidationError("catalog", f"Catalog missing required fields: {missing}", str(path))

    if not isinstance(cat["instanceId"], str) or not cat["instanceId"].strip():
        raise InputValidationError("catalog", "Catalog 'instanceId' must be a non-empty string", str(path))
    if not isinstance(cat["keys"], list) or len(cat["keys"]) == 0:
        raise InputValidationError("catalog", "Catalog 'keys' must be a non-empty array", str(path))
    if not isinstance(cat["revokedReceipts"], list):
        raise InputValidationError("catalog", "Catalog 'revokedReceipts' must be an array", str(path))
    if not isinstance(cat["policy"], dict) or not isinstance(cat["policy"].get("decisionVersion"), str):
        raise InputValidationError("catalog", "Catalog 'policy.decisionVersion' must be a string", str(path))
    if not isinstance(cat["receipts"], dict) or len(cat["receipts"]) == 0:
        raise InputValidationError("catalog", "Catalog 'receipts' must be a non-empty map", str(path))

    meta = {
        "path": str(path),
        "sha256": sha256_file(path),
        "receipt_count": len(cat["receipts"]),
        "revoked_count": len(cat["revokedReceipts"]),
        "decision_version": cat["policy"]["decisionVersion"],
        "status": "VALID",
    }
    return cat, meta


def validate_migrations_dir(path: Path) -> tuple[list[Path], dict[str, Any]]:
    """Validate --migrations-dir exists, is a directory, and contains readable SQL files."""
    if not path.exists():
        raise InputValidationError("migrations_dir", f"Directory does not exist: {path}", str(path))
    if not path.is_dir():
        raise InputValidationError("migrations_dir", f"Path is not a directory: {path}", str(path))

    sql_files = sorted(p for p in path.iterdir() if p.is_file() and p.suffix.lower() == ".sql")
    if not sql_files:
        raise InputValidationError("migrations_dir", f"Directory contains 0 *.sql migration files: {path}", str(path))

    file_hashes: dict[str, str] = {}
    for sf in sql_files:
        try:
            sf.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            raise InputValidationError("migrations_dir", f"Unreadable SQL file {sf.name} ({type(exc).__name__})", str(sf)) from exc
        file_hashes[sf.name] = sha256_file(sf)

    meta = {
        "path": str(path),
        "sql_file_count": len(sql_files),
        "sql_sha256": file_hashes,
        "status": "VALID",
    }
    return sql_files, meta


def load_from_dir(data_dir: Path) -> tuple[dict[str, list[dict[str, Any]]], dict[str, Any]]:
    """Load all required db_<table_name>.json snapshots fail-closed."""
    if not data_dir.exists():
        raise InputValidationError("data_dir", f"Snapshot directory does not exist: {data_dir}", str(data_dir))
    if not data_dir.is_dir():
        raise InputValidationError("data_dir", f"Snapshot path is not a directory: {data_dir}", str(data_dir))

    data: dict[str, list[dict[str, Any]]] = {}
    file_hashes: dict[str, str] = {}
    for tbl in REQUIRED_TABLES:
        fp = data_dir / f"db_{tbl}.json"
        if not fp.exists() or not fp.is_file():
            raise InputValidationError("data_dir", f"Missing required table snapshot file: {fp.name}", str(fp))
        try:
            rows = json.loads(fp.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise InputValidationError("data_dir", f"Corrupt JSON in {fp.name} ({type(exc).__name__})", str(fp)) from exc
        if not isinstance(rows, list) or any(not isinstance(r, dict) for r in rows):
            raise InputValidationError("data_dir", f"Snapshot {fp.name} must be a JSON array of objects", str(fp))
        data[tbl] = rows
        file_hashes[fp.name] = sha256_file(fp)

    return data, {"source_type": "snapshot_dir", "path": str(data_dir), "files_sha256": file_hashes, "status": "VALID"}


def export_from_postgres(
    container: str,
    db: str,
    user: str,
    docker_bin: str = "docker",
    docker_context: str | None = None,
) -> tuple[dict[str, list[dict[str, Any]]], dict[str, Any]]:
    """Export all 9 required curriculum tables cleanly from PostgreSQL as JSON."""
    out: dict[str, list[dict[str, Any]]] = {}
    base_cmd = [docker_bin]
    if docker_context:
        base_cmd.extend(["--context", docker_context])

    for tbl in REQUIRED_TABLES:
        sql = f"SELECT COALESCE(json_agg(t), '[]'::json)::text FROM public.{tbl} t;"
        try:
            res = subprocess.run(
                [*base_cmd, "exec", "-i", container, "psql", "-U", user, "-d", db, "-Atc", sql],
                capture_output=True, text=True, encoding="utf-8", check=True,
            )
        except (OSError, subprocess.CalledProcessError) as exc:
            raise InputValidationError("postgres", f"Failed querying public.{tbl} in container '{container}'", container) from exc
        out[tbl] = json.loads(res.stdout.strip() or "[]")

    return out, {"source_type": "postgres_container", "container": container, "database": db, "status": "VALID"}


def check_unicode_and_approval(data: dict[str, list[dict[str, Any]]], findings: list[AuditFinding]) -> tuple[int, int]:
    """Check NFC normalization, corrupt chars, and approval gates across tables."""
    text_fields = (
        "word", "traditional", "pinyin", "han_viet", "part_of_speech", "meaning_vi",
        "example_zh", "example_pinyin", "example_vi", "title", "structure",
        "explanation_vi", "question_text", "correct_answer", "explanation",
        "passage_text", "translation_text", "vocabulary_notes", "decomposition",
        "character", "radical", "name", "meaning",
    )
    uni_checked = 0
    app_checked = 0
    for table, rows in data.items():
        if table in ("lessons", "kanji_radicals"):
            continue
        for row in rows:
            rid = row.get("id", "?")
            app_checked += 1
            if row.get("review_status") not in (None, "APPROVED"):
                findings.append(AuditFinding("HIGH", "APPROVAL", table, rid, f"Unexpected review_status={row.get('review_status')}"))
            if row.get("needs_human_check") is True:
                findings.append(AuditFinding("HIGH", "APPROVAL", table, rid, "needs_human_check=true"))
            uni_checked += 1
            for key in text_fields:
                val = row.get(key)
                if not isinstance(val, str):
                    continue
                if unicodedata.normalize("NFC", val) != val:
                    findings.append(AuditFinding("HIGH", "UNICODE_NFC", table, rid, f"Non-NFC text in {key}"))
                if "\ufffd" in val:
                    findings.append(AuditFinding("HIGH", "CORRUPT_CHAR", table, rid, f"Replacement char U+FFFD in {key}"))
    return uni_checked, app_checked


def check_lesson_and_fk_coverage(
    data: dict[str, list[dict[str, Any]]],
    findings: list[AuditFinding],
    min_vocab: int | None = None,
    min_lessons: int | None = None,
) -> tuple[bool, int]:
    """Check non-empty tables, lesson mapping completeness, FK integrity, and min thresholds."""
    coverage_ok = True
    checked = 0

    for tbl in REQUIRED_TABLES:
        checked += len(data.get(tbl, []))
        if len(data.get(tbl, [])) == 0:
            coverage_ok = False
            findings.append(AuditFinding("HIGH", "COVERAGE_EMPTY_TABLE", tbl, "*", f"Required table '{tbl}' has 0 rows"))

    if min_vocab is not None and len(data.get("vocabulary", [])) < min_vocab:
        coverage_ok = False
        findings.append(AuditFinding("HIGH", "COVERAGE_THRESHOLD", "vocabulary", "*", f"Expected at least {min_vocab} rows, found {len(data.get('vocabulary', []))}"))

    if min_lessons is not None and len(data.get("lessons", [])) < min_lessons:
        coverage_ok = False
        findings.append(AuditFinding("HIGH", "COVERAGE_THRESHOLD", "lessons", "*", f"Expected at least {min_lessons} rows, found {len(data.get('lessons', []))}"))

    lesson_ids = {row["id"] for row in data.get("lessons", []) if "id" in row}
    vocab_lessons: set[Any] = set()
    for v in data.get("vocabulary", []):
        lid = v.get("lesson_id")
        vocab_lessons.add(lid)
        if lid is not None and lid not in lesson_ids:
            coverage_ok = False
            findings.append(AuditFinding("HIGH", "FK_INTEGRITY", "vocabulary", v.get("id", "?"), f"Dangling lesson_id={lid}"))
    for empty_id in sorted(lid for lid in lesson_ids - vocab_lessons):
        coverage_ok = False
        findings.append(AuditFinding("HIGH", "EMPTY_LESSON", "lessons", empty_id, "Lesson has zero vocabulary rows"))

    hanzi_ids = {row["id"] for row in data.get("hanzi", []) if "id" in row}
    rad_ids = {row["id"] for row in data.get("radicals", []) if "id" in row}
    for kr in data.get("kanji_radicals", []):
        kid, rid = kr.get("kanji_id"), kr.get("radical_id")
        if kid not in hanzi_ids or rid not in rad_ids:
            coverage_ok = False
            findings.append(AuditFinding("HIGH", "FK_INTEGRITY", "kanji_radicals", f"{kid}:{rid}", "Dangling kanji_radicals foreign key"))

    rule_ids = {row["id"] for row in data.get("grammar_rules", []) if "id" in row}
    for ge in data.get("grammar_exercises", []):
        grid = ge.get("grammar_rule_id")
        if grid not in rule_ids:
            coverage_ok = False
            findings.append(AuditFinding("HIGH", "FK_INTEGRITY", "grammar_exercises", ge.get("id", "?"), f"Dangling grammar_rule_id={grid}"))

    return coverage_ok, checked


def check_mock_exam_presets(presets: list[dict[str, Any]], findings: list[AuditFinding]) -> int:
    """Validate structural integrity of mock_exam_presets rows."""
    seen_levels: set[int] = set()
    for p in presets:
        pid = p.get("id", "?")
        lvl = p.get("hsk_level")
        max_s = p.get("maximum_score")
        pass_s = p.get("passing_score")
        dur = p.get("duration_minutes")
        if not isinstance(lvl, int) or lvl < 1 or lvl > 6:
            findings.append(AuditFinding("HIGH", "MOCK_PRESET", "mock_exam_presets", pid, f"Invalid hsk_level={lvl}"))
        else:
            seen_levels.add(lvl)
        if not isinstance(max_s, int) or max_s <= 0 or not isinstance(pass_s, int) or pass_s <= 0 or pass_s > max_s:
            findings.append(AuditFinding("HIGH", "MOCK_PRESET", "mock_exam_presets", pid, f"Invalid scoring max={max_s} pass={pass_s}"))
        if not isinstance(dur, int) or dur <= 0:
            findings.append(AuditFinding("HIGH", "MOCK_PRESET", "mock_exam_presets", pid, f"Invalid duration_minutes={dur}"))
        raw_sec = p.get("sections_json")
        try:
            sec = json.loads(raw_sec) if isinstance(raw_sec, str) else raw_sec
            if not isinstance(sec, dict) or sum(int(v) for v in sec.values()) != max_s:
                findings.append(AuditFinding("HIGH", "MOCK_PRESET", "mock_exam_presets", pid, f"sections_json weights mismatch max={max_s}: {raw_sec}"))
        except Exception:
            findings.append(AuditFinding("HIGH", "MOCK_PRESET", "mock_exam_presets", pid, f"Unparseable sections_json: {raw_sec}"))
    return len(presets)


def check_catalog_parity(vocab: list[dict[str, Any]], cat: dict[str, Any], findings: list[AuditFinding]) -> int:
    """Verify catalog receipts match VOCAB_CONTENT_V2 digests, capabilities, and non-revocation."""
    instance_id = cat["instanceId"]
    receipts = cat["receipts"]
    revoked_entries = cat.get("revokedReceipts", [])
    revoked_ids: set[str] = set()
    revoked_pairs: set[tuple[str | None, str | None]] = set()
    for item in revoked_entries:
        if isinstance(item, str):
            revoked_ids.add(item)
        elif isinstance(item, dict):
            revoked_pairs.add((item.get("issuerId"), item.get("verificationId")))

    verified_count = 0
    for row in vocab:
        vid = row.get("id")
        identity = f"{instance_id}:vocabulary:{vid}"
        b64 = receipts.get(identity)
        if not b64 or not isinstance(b64, str):
            findings.append(AuditFinding("HIGH", "CATALOG", "vocabulary", vid, "Missing publication receipt"))
            continue
        try:
            rec = decode_b64url_json(b64)
            pay = decode_b64url_json(rec["payload"])
        except Exception as exc:
            findings.append(AuditFinding("HIGH", "CATALOG_RECEIPT_CORRUPT", "vocabulary", vid, f"Corrupt receipt encoding: {type(exc).__name__}"))
            continue

        ver_id = pay.get("verificationId")
        iss_id = pay.get("issuerId")
        if (ver_id in revoked_ids) or ((iss_id, ver_id) in revoked_pairs):
            findings.append(AuditFinding("HIGH", "CATALOG_REVOKED", "vocabulary", vid, f"Receipt {ver_id} is revoked"))
            continue

        expected = compute_vocab_digest_v2(row)
        actual = pay.get("subject", {}).get("contentDigest")
        if actual != expected:
            findings.append(AuditFinding("HIGH", "CATALOG_DIGEST", "vocabulary", vid, f"Digest mismatch ({actual} != {expected})"))
            continue
        hv_cap = bool(pay.get("capabilities", {}).get("hanViet"))
        has_hv = row.get("han_viet") is not None
        if has_hv and not hv_cap:
            findings.append(AuditFinding("HIGH", "CATALOG_CAPABILITY", "vocabulary", vid, "han_viet present in DB but capabilities.hanViet=false"))
            continue
        verified_count += 1
    return verified_count


def check_cedict_vocabulary(
    vocab: list[dict[str, Any]],
    trad_map: dict[str, set[str]],
    base_py_map: dict[str, set[str]],
    findings: list[AuditFinding],
    min_coverage_ratio: float = 0.85,
) -> dict[str, Any]:
    """Run strictly bounded CC-CEDICT checks: headword Traditional & tone-stripped base Pinyin."""
    trad_checked = 0
    base_py_checked = 0
    not_indexed: list[int] = []

    for row in vocab:
        vid = row["id"]
        word = row.get("word") or ""
        trad = row.get("traditional") or word
        py = row.get("pinyin") or ""
        if word == "脏":
            if trad != "髒":
                findings.append(AuditFinding("HIGH", "SPLIT_TRAD", "vocabulary", vid, f"脏 zāng requires 髒, found {trad}"))
            trad_checked += 1
            continue

        if word not in trad_map:
            not_indexed.append(vid)
            continue

        trad_checked += 1
        if trad not in trad_map[word]:
            findings.append(AuditFinding("MEDIUM", "CEDICT_TRAD", "vocabulary", vid, f"{word} trad={trad} not in CEDICT {sorted(trad_map[word])}"))

        if py.strip():
            base_py_checked += 1
            variants = [strip_tones(re.sub(r"[\s'·-]", "", part.strip())) for part in py.split("/") if part.strip()]
            ced_bases = base_py_map.get(word, set())
            if ced_bases and not any(v in ced_bases for v in variants):
                findings.append(AuditFinding("HIGH", "CEDICT_BASE_PINYIN", "vocabulary", vid, f"{word} pinyin={py} base mismatch against CEDICT {sorted(ced_bases)}"))

    coverage_ratio = (trad_checked / len(vocab)) if vocab else 0.0
    if vocab and coverage_ratio < min_coverage_ratio:
        findings.append(
            AuditFinding(
                "HIGH",
                "CEDICT_COVERAGE",
                "vocabulary",
                "*",
                f"CC-CEDICT indexed only {trad_checked}/{len(vocab)} ({coverage_ratio:.1%}) below required {min_coverage_ratio:.0%}",
            )
        )

    return {
        "headwords_in_cedict": trad_checked,
        "coverage_ratio": round(coverage_ratio, 4),
        "base_pinyin_checked": base_py_checked,
        "headwords_not_single_cedict_entry": not_indexed,
    }


def check_vocabulary(vocab: list[dict[str, Any]], findings: list[AuditFinding]) -> int:
    """Run deterministic linguistic, formatting, sandhi, and parity checks across vocabulary rows."""
    aspect_guo_re = re.compile(r"\b(?:xià|xué|jiāo)guò\b|\b(?:fùxí|dòngyáo|shēnghuó)\s+guò\b", re.I)
    repeated_vi_re = re.compile(r"\b(học|qua|bước|một)\s+\1\b|rau thức ăn", re.I | re.U)
    cjk_hybrid_re = re.compile(r"\([\u4e00-\u9fff]+\s+biệt\b|\(动\)|\(介:")

    for row in vocab:
        vid = row["id"]
        word = row.get("word") or ""
        trad = row.get("traditional") or word
        py = row.get("pinyin") or ""
        hv = row.get("han_viet") or ""
        mv = row.get("meaning_vi") or ""
        ez = row.get("example_zh") or ""
        ep = row.get("example_pinyin") or ""
        ev = row.get("example_vi") or ""

        if word == "脏" and trad != "髒":
            findings.append(AuditFinding("HIGH", "SPLIT_TRAD", "vocabulary", vid, f"脏 zāng requires 髒, found {trad}"))

        if vid == 821241 and hv != "Băng tương":
            findings.append(AuditFinding("HIGH", "HAN_VIET_NOM", "vocabulary", vid, f"冰箱 must use Băng tương, found {hv}"))

        if word == "只" and py == "zhī" and "zhǐ" in ep.lower():
            findings.append(AuditFinding("HIGH", "WRONG_HOMOGRAPH_EX", "vocabulary", vid, f"Target 只(zhī) example uses zhǐ: {ez}"))

        if re.search(r"zhǎo\s+b[úù]\s+dào|tīng\s+b[úù]\s+dǒng|xíng\s+b[úù]\s+xíng", ep, re.I):
            findings.append(AuditFinding("HIGH", "POTENTIAL_COMP_TONE", "vocabulary", vid, f"Potential/A-not-A 不 must be neutral tone bu: {ep}"))

        if aspect_guo_re.search(ep):
            findings.append(AuditFinding("MEDIUM", "ASPECT_GUO_TONE", "vocabulary", vid, f"Experiential particle 过 after verb must be neutral guo: {ep}"))

        if any(p in ep for p in ("dàfāng", "zhídé", "bànhuìr", "mēnqì", "biànde")):
            findings.append(AuditFinding("MEDIUM", "TONE_OR_SPACING", "vocabulary", vid, f"Unexpected tone or spacing variant in ep: {ep}"))

        if "xīnhào" in ep and "新号" in ez:
            findings.append(AuditFinding("MEDIUM", "PINYIN_SPACING", "vocabulary", vid, f"新号 should be spaced 'xīn hào', not 'xīnhào': {ep}"))

        if word == "一边" and "yìbiān" not in ep.lower() and "yībiān" not in ep.lower():
            findings.append(AuditFinding("LOW", "HEADWORD_MISSING", "vocabulary", vid, f"Example missing target form: {ep}"))

        if any(bad_zh in ez for bad_zh in ("搬家到", "留学同学", "一下子长高", "差不多没有认得", "一个很大的绿色草地", "用黑板写出", "一家好高中", "一家好大学")) or re.search(r"喜欢的季(?![节])", ez):
            findings.append(AuditFinding("HIGH", "GRAMMAR_COLLOCATION", "vocabulary", vid, f"Broken grammar/collocation in ez: {ez}"))

        toks = re.findall(r"[A-Za-zāáǎàēéěèīíǐìōóǒòūúǔùǖǘǚǜü']+", ep)
        for i, tok in enumerate(toks[:-1]):
            syl1 = first_syllable(toks[i + 1].lower())
            if not syl1:
                continue
            nt = tone_of_syllable(syl1)
            low = tok.lower()
            if low == "yì" and nt == 4:
                findings.append(AuditFinding("HIGH", "YI_SANDHI", "vocabulary", vid, f"yì before tone-4 '{toks[i+1]}' must be yí: {ep}"))
            if low == "yí" and nt in (1, 2, 3):
                findings.append(AuditFinding("HIGH", "YI_SANDHI", "vocabulary", vid, f"yí before tone-{nt} '{toks[i+1]}' must be yì: {ep}"))
            if low == "bú" and nt in (1, 2, 3) and "不" in ez:
                findings.append(AuditFinding("HIGH", "BU_SANDHI", "vocabulary", vid, f"bú before tone-{nt} '{toks[i+1]}' must be bù: {ep}"))

        ez_no_er = re.sub(r"(?<![女])儿(?![童子])", "", ez)
        zh_cnt = len(re.findall(r"[\u4e00-\u9fff]", ez_no_er))
        ep_clean = strip_tones(ep)
        ep_syls = 0
        for ew in re.findall(r"[a-zü]+", ep_clean.replace("'", " ")):
            if len(ew) > 2 and ew.endswith("r") and not ew.endswith(("er", "ar", "or", "ir", "ur")):
                ew = ew[:-1]
            elif ew in ("nar", "zher", "zhar", "wanr", "huir", "dianr", "tianr", "tiaor", "hair"):
                ew = ew[:-1]
            ep_syls += len(re.findall(r"[aeiouü]+(?:ng|n)?", ew))
        if abs(zh_cnt - ep_syls) >= 2:
            findings.append(AuditFinding("HIGH", "SYLLABLE_PARITY", "vocabulary", vid, f"zh={zh_cnt} vs py={ep_syls}: {ez} // {ep}"))

        if repeated_vi_re.search(ev) or repeated_vi_re.search(mv) or "nhiều việc đặc biệt" in ev:
            findings.append(AuditFinding("HIGH", "VI_TYPO", "vocabulary", vid, f"Mistranslation/typo in Vietnamese text for {vid}"))

        if cjk_hybrid_re.search(mv):
            findings.append(AuditFinding("HIGH", "CJK_IN_VI", "vocabulary", vid, f"Leaked CJK fragment in Vietnamese prose: {mv}"))

        if re.search(r"chàbuduō", mv):
            findings.append(AuditFinding("MEDIUM", "PINYIN_LEAK_VI", "vocabulary", vid, f"Leaked raw Pinyin in mvi: {mv}"))

        if any(err in mv for err in ("'biànlì' thuận tiện", "gợi dùng trong", "cùng lúc' với mà", "ràng ai làm gì", "phân biệt chung đồ mặc", "xe buýt động cơ", "匹 hoặc 只", "Năm kia tới", "sạc điện", "làm bài tập trò chơi", "dính líu tới")):
            findings.append(AuditFinding("HIGH", "GARBLED_MVI", "vocabulary", vid, f"Garbled/wrong meaning_vi: {mv}"))

    return len(vocab)


def check_grammar_and_reading(data: dict[str, list[dict[str, Any]]], findings: list[AuditFinding]) -> int:
    """Validate grammar rules, grammar exercises, and reading passage level bounds."""
    cap_re = re.compile(r"\b(hànyǔ|zhōngguó|zhōngguórén|yuènán|hànzì)\b")
    checked = 0
    for gr in data.get("grammar_rules", []):
        checked += 1
        gid = gr["id"]
        exs = gr.get("examples_json") or "[]"
        if cap_re.search(exs):
            findings.append(AuditFinding("MEDIUM", "PINYIN_CAP", "grammar_rules", gid, f"Uncapitalized proper noun pinyin in examples: {exs}"))
        if gid == 830014 and "nhưng tôi rất thích học" in exs:
            findings.append(AuditFinding("MEDIUM", "HALLUCINATED_VI", "grammar_rules", gid, "Extra 'rất' in 我喜欢学 translation"))

    for ge in data.get("grammar_exercises", []):
        checked += 1
        gid = ge["id"]
        et = ge.get("exercise_type")
        qt = ge.get("question_text") or ""
        ca = ge.get("correct_answer") or ""
        opts = json.loads(ge.get("options_json") or "[]")
        if et == "MULTIPLE_CHOICE":
            if ca not in opts or len(opts) != len(set(opts)):
                findings.append(AuditFinding("HIGH", "MC_OPTIONS", "grammar_exercises", gid, f"Invalid MC options={opts} ca={ca}"))
            if gid == 840078 and "bị động 被" in qt:
                findings.append(AuditFinding("HIGH", "ANSWER_LEAK", "grammar_exercises", gid, f"Prompt leaks answer 被: {qt}"))

    forbidden_rp_oov = {
        1: ("一杯", "咖啡", "饭馆", "一起", "大卫", "美国", "英国", "越南"),
        2: ("心情", "作者", "公共汽车"),
        3: ("工作人员", "求助", "信息", "过期"),
    }
    for rp in data.get("reading_passages", []):
        checked += 1
        rid = rp["id"]
        lvl = rp.get("hsk_level")
        combined = (rp.get("passage_text") or "") + " " + (rp.get("questions_json") or "")
        for tok in forbidden_rp_oov.get(lvl, ()):
            if tok in combined:
                findings.append(AuditFinding("HIGH", "READING_OOV", "reading_passages", rid, f"L{lvl} reading contains >HSK{lvl} token '{tok}'"))
    return checked


def check_hanzi_and_radicals(data: dict[str, list[dict[str, Any]]], findings: list[AuditFinding]) -> int:
    """Validate hanzi etymologies, radical names, and kanji_radicals links."""
    checked = 0
    for h in data.get("hanzi", []):
        checked += 1
        hid = h["id"]
        dec = h.get("decomposition") or ""
        if hid == 860060 and "不 (bất, gợi âm" in dec:
            findings.append(AuditFinding("HIGH", "HANZI_ETYM", "hanzi", hid, f"False phonetic claim in 环: {dec}"))
        if hid == 860051 and dec.endswith("gợi âm dương."):
            findings.append(AuditFinding("MEDIUM", "HANZI_ETYM", "hanzi", hid, f"Ambiguous simplified phonetic note in 场: {dec}"))

    for r in data.get("radicals", []):
        checked += 1
        rname = r.get("name") or ""
        if r["id"] == 870028 and ("走之旁" in rname or rname.startswith("走 (")):
            findings.append(AuditFinding("MEDIUM", "RADICAL_NAME", "radicals", r["id"], f"Non-uniform radical name format: {rname}"))
        if r["id"] == 870019 and "xích" not in rname.lower():
            findings.append(AuditFinding("LOW", "RADICAL_NAME", "radicals", r["id"], f"Missing orthodox Han-Viet 'Xich' on 彳: {rname}"))

    # V9 independent academic double-check invariants:
    # 1) No literal backslash-quote escape artifacts (\\") in persisted PostgreSQL text across tables
    for tname in ("vocabulary", "grammar_rules", "grammar_exercises", "reading_passages", "hanzi", "radicals"):
        for row in data.get(tname, []):
            checked += 1
            for fld, val in row.items():
                if isinstance(val, str) and '\\"' in val:
                    findings.append(AuditFinding("MEDIUM", "ESCAPED_QUOTE_ARTIFACT", tname, row.get("id", 0), f"Literal \\\\\" in {fld}: {val[:80]}"))

    # 2) Vocabulary & grammar cross-checks caught in V9 audit
    vocab_by_id = {v.get("id"): v for v in data.get("vocabulary", []) if v.get("id") is not None}
    for v in data.get("vocabulary", []):
        checked += 1
        vid = v.get("id")
        ez = (v.get("example_zh") or "").strip()
        ep = (v.get("example_pinyin") or "").strip()
        ev = (v.get("example_vi") or "").strip()
        hv = v.get("han_viet")
        if vid == 821225 and "Zǎoshang chī le" in ep and "Māma zuò" not in ep:
            findings.append(AuditFinding("CRITICAL", "EXAMPLE_PINYIN_MISMATCH", "vocabulary", vid, "Mismatched V8 draft example_pinyin on 饱"))
        if vid == 821119 and "hát rất vui vẻ" in ev and "vừa hát" not in ev:
            findings.append(AuditFinding("HIGH", "EXAMPLE_VI_REGRESSION", "vocabulary", vid, "V8 lost 'vừa hát vừa bước vào' meaning on 地"))
        if vid == 820444 and "hai mươi cân" in ev.lower():
            findings.append(AuditFinding("HIGH", "UNIT_CONTRADICTION", "vocabulary", vid, "公斤 example_vi confuses kg with cân"))
        if vid == 821112 and "一个大床" in ez:
            findings.append(AuditFinding("MEDIUM", "CLASSIFIER_CONTRADICTION", "vocabulary", vid, "床 meaning_vi teaches 张 yet example uses 一个大床"))
        if vid in (820379, 821131) and "nàbian" in ep.lower():
            findings.append(AuditFinding("LOW", "PINYIN_TONE_CONSISTENCY", "vocabulary", vid, "Use nàbiān consistently with CTI and 821043"))
        if vid == 820466 and hv == "Tầng xuất bất cùng":
            findings.append(AuditFinding("MEDIUM", "HAN_VIET_ORTHODOX", "vocabulary", vid, "Orthodox Han-Viet for 层出不穷 is 'Tằng xuất bất cùng'"))
        if vid == 820478 and hv == "Uấn nhưỡng":
            findings.append(AuditFinding("MEDIUM", "HAN_VIET_TONE", "vocabulary", vid, "Orthodox Han-Viet for 酝酿 is 'Uẩn nhưỡng'"))
        if vid in (821567, 821594) and hv and "tạp" in hv.lower() and vocab_by_id.get(821399, {}).get("han_viet") is None:
            findings.append(AuditFinding("MEDIUM", "LOANWORD_HV_INCONSISTENT", "vocabulary", vid, f"Loanword 卡 compound has '{hv}' while 821399 卡 is NULL"))
        # General Chinese char vs Pinyin syllable length correspondence on pure CJK sentences without erhua/digits
        if ez and ep and not re.search(r"[0-9A-Za-z儿]", ez):
            zh_n = len(re.findall(r"[\u4e00-\u9fff]", ez))
            py_n = len([t for t in ep.replace("'", " ").replace("’", " ").replace("-", " ").split() if any(c.isalpha() for c in t)])
            if zh_n >= 6 and py_n > zh_n:
                findings.append(AuditFinding("HIGH", "PINYIN_SYLLABLE_OVERFLOW", "vocabulary", vid, f"Pinyin token count ({py_n}) exceeds Chinese char count ({zh_n})"))

    for gr in data.get("grammar_rules", []):
        checked += 1
        exs = gr.get("examples") or gr.get("examples_json") or []
        if isinstance(exs, str):
            try:
                exs = json.loads(exs)
            except Exception:
                exs = []
        if gr.get("id") == 830025 and any("yígè" in (ex.get("pinyin") or "") for ex in exs if isinstance(ex, dict)):
            findings.append(AuditFinding("LOW", "PINYIN_SPACING", "grammar_rules", 830025, "Standardize 'yígè' -> 'yí gè'"))

    bad_links = {(860006, 870001), (860016, 870001)}
    for kr in data.get("kanji_radicals", []):
        checked += 1
        pair = (kr["kanji_id"], kr["radical_id"])
        if pair in bad_links:
            findings.append(AuditFinding("HIGH", "RADICAL_LINK", "kanji_radicals", f"{pair[0]}:{pair[1]}", "False radical link to 亻"))
    return checked


def check_flyway_migrations(sql_files: list[Path], findings: list[AuditFinding]) -> int:
    """Verify V8+ SQL files do not embed semicolons inside single-quoted string literals."""
    checked = 0
    for sql_file in sql_files:
        m = re.match(r"^V(\d+)__", sql_file.name)
        if m and int(m.group(1)) < 8:
            continue
        checked += 1
        txt = sql_file.read_text(encoding="utf-8")
        in_str = False
        i = 0
        line_no = 1
        while i < len(txt):
            ch = txt[i]
            if ch == "\n":
                line_no += 1
            elif ch == "'" and (not in_str):
                in_str = True
            elif ch == "'" and in_str:
                if i + 1 < len(txt) and txt[i + 1] == "'":
                    i += 1
                else:
                    in_str = False
            elif ch == ";" and in_str:
                findings.append(AuditFinding("HIGH", "FLYWAY_SEMICOLON", sql_file.name, line_no, "Semicolon inside SQL single-quoted string literal"))
            i += 1
    return checked


def emit_report(payload: dict[str, Any], out_path: Path | None) -> None:
    """Write structured JSON payload either to --out or UTF-8 stdout."""
    text = json.dumps(payload, ensure_ascii=False, indent=2)
    if out_path:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(text, encoding="utf-8")
    else:
        sys.stdout.buffer.write((text + "\n").encode("utf-8"))
        sys.stdout.buffer.flush()


def main() -> int:
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8", errors="replace")
    parser = argparse.ArgumentParser(description="Fail-closed audit validator for Jiayou Chinese curriculum content.")
    parser.add_argument("--mode", choices=("acceptance", "structural"), default="acceptance", help="Audit mode (default: acceptance requires catalog, cedict, and migrations-dir)")
    parser.add_argument("--data-dir", type=Path, help="Directory with db_*.json exports")
    parser.add_argument("--container", help="Docker Postgres container name to query live")
    parser.add_argument("--db", default="jiayou_local", help="Database name when using --container")
    parser.add_argument("--user", default="jiayou_operator", help="Postgres user when using --container")
    parser.add_argument("--docker-bin", default="docker", help="Path to docker binary")
    parser.add_argument("--docker-context", default=None, help="Optional Docker context (e.g. desktop-linux)")
    parser.add_argument("--catalog", type=Path, help="Path to local-publication/catalog.json")
    parser.add_argument("--cedict", type=Path, help="Path to cedict.txt.gz")
    parser.add_argument("--migrations-dir", type=Path, help="Directory containing Flyway *.sql files")
    parser.add_argument("--min-vocab", type=int, default=None, help="Minimum required vocabulary row count")
    parser.add_argument("--min-lessons", type=int, default=None, help="Minimum required lessons row count")
    parser.add_argument("--out", type=Path, help="Optional JSON output report path")
    args = parser.parse_args()

    if bool(args.data_dir) == bool(args.container):
        parser.error("Provide exactly one of --data-dir or --container")

    checks_status: dict[str, dict[str, Any]] = {
        name: {"status": "NOT_RUN", "reason": "Pending execution", "checked_rows": 0, "findings_count": 0}
        for name in EXPECTED_CHECKS
    }
    inputs_meta: dict[str, Any] = {}
    blocked_reasons: list[str] = []

    if args.mode == "acceptance":
        for flag_name, val in (("--catalog", args.catalog), ("--cedict", args.cedict), ("--migrations-dir", args.migrations_dir)):
            if val is None:
                blocked_reasons.append(f"Acceptance mode requires {flag_name}")

    # Load and validate every provided input fail-closed
    data: dict[str, list[dict[str, Any]]] | None = None
    cat_obj: dict[str, Any] | None = None
    ced_trad: dict[str, set[str]] | None = None
    ced_py: dict[str, set[str]] | None = None
    sql_files: list[Path] | None = None

    try:
        if args.container:
            data, src_meta = export_from_postgres(args.container, args.db, args.user, args.docker_bin, args.docker_context)
        else:
            data, src_meta = load_from_dir(args.data_dir)
        inputs_meta["corpus"] = src_meta
        checks_status["schema_and_tables_loaded"] = {"status": "PASS", "reason": None, "checked_rows": sum(len(v) for v in data.values()), "findings_count": 0}
    except InputValidationError as exc:
        inputs_meta["corpus"] = {"status": "INVALID", "path": exc.path, "error": exc.reason}
        checks_status["schema_and_tables_loaded"] = {"status": "BLOCKED", "reason": exc.reason, "checked_rows": 0, "findings_count": 0}
        blocked_reasons.append(str(exc))

    if args.catalog is not None:
        try:
            cat_obj, cat_meta = validate_and_load_catalog(args.catalog)
            inputs_meta["catalog"] = cat_meta
        except InputValidationError as exc:
            inputs_meta["catalog"] = {"status": "INVALID", "path": exc.path, "error": exc.reason}
            checks_status["catalog_digest_and_receipt_parity"] = {"status": "BLOCKED", "reason": exc.reason, "checked_rows": 0, "findings_count": 0}
            blocked_reasons.append(str(exc))
    else:
        inputs_meta["catalog"] = {"status": "OMITTED"}
        checks_status["catalog_digest_and_receipt_parity"] = {"status": "BLOCKED" if args.mode == "acceptance" else "NOT_RUN", "reason": "Missing --catalog input", "checked_rows": 0, "findings_count": 0}

    if args.cedict is not None:
        try:
            ced_trad, ced_py, ced_meta = load_cedict(args.cedict)
            inputs_meta["cedict"] = ced_meta
        except InputValidationError as exc:
            inputs_meta["cedict"] = {"status": "INVALID", "path": exc.path, "error": exc.reason}
            checks_status["cedict_headword_traditional_and_base_pinyin"] = {"status": "BLOCKED", "reason": exc.reason, "checked_rows": 0, "findings_count": 0}
            blocked_reasons.append(str(exc))
    else:
        inputs_meta["cedict"] = {"status": "OMITTED"}
        checks_status["cedict_headword_traditional_and_base_pinyin"] = {"status": "BLOCKED" if args.mode == "acceptance" else "NOT_RUN", "reason": "Missing --cedict input", "checked_rows": 0, "findings_count": 0}

    if args.migrations_dir is not None:
        try:
            sql_files, mig_meta = validate_migrations_dir(args.migrations_dir)
            inputs_meta["migrations_dir"] = mig_meta
        except InputValidationError as exc:
            inputs_meta["migrations_dir"] = {"status": "INVALID", "path": exc.path, "error": exc.reason}
            checks_status["flyway_v8_sql_semicolon_safety"] = {"status": "BLOCKED", "reason": exc.reason, "checked_rows": 0, "findings_count": 0}
            blocked_reasons.append(str(exc))
    else:
        inputs_meta["migrations_dir"] = {"status": "OMITTED"}
        checks_status["flyway_v8_sql_semicolon_safety"] = {"status": "BLOCKED" if args.mode == "acceptance" else "NOT_RUN", "reason": "Missing --migrations-dir input", "checked_rows": 0, "findings_count": 0}

    if blocked_reasons or data is None:
        payload = {
            "schema_version": SCHEMA_VERSION,
            "tool_version": TOOL_VERSION,
            "checked_at_utc": datetime.now(timezone.utc).isoformat(),
            "mode": args.mode,
            "overall_status": "BLOCKED",
            "acceptance_ready": False,
            "blocked_reasons": blocked_reasons,
            "inputs": inputs_meta,
            "expected_checks": list(EXPECTED_CHECKS),
            "executed_checks": [k for k, v in checks_status.items() if v["status"] in ("PASS", "FAIL")],
            "not_run_checks": [{"name": k, **v} for k, v in checks_status.items() if v["status"] in ("NOT_RUN", "BLOCKED")],
            "checks": checks_status,
            "counts": {k: len(v) for k, v in data.items()} if data else {},
            "finding_count": 0,
            "high_count": 0,
            "findings": [],
        }
        emit_report(payload, args.out)
        print("AUDIT BLOCKED: " + "; ".join(blocked_reasons), file=sys.stderr)
        return 2

    findings: list[AuditFinding] = []

    def record_check(name: str, checked_rows: int, before_len: int) -> None:
        delta = len(findings) - before_len
        checks_status[name] = {
            "status": "FAIL" if delta > 0 else "PASS",
            "reason": f"{delta} finding(s)" if delta > 0 else None,
            "checked_rows": checked_rows,
            "findings_count": delta,
        }

    b0 = len(findings)
    uni_c, app_c = check_unicode_and_approval(data, findings)
    uni_f = [f for f in findings[b0:] if f.category in ("UNICODE_NFC", "CORRUPT_CHAR")]
    app_f = [f for f in findings[b0:] if f.category == "APPROVAL"]
    checks_status["unicode_nfc_and_corruption"] = {"status": "FAIL" if uni_f else "PASS", "reason": None if not uni_f else f"{len(uni_f)} finding(s)", "checked_rows": uni_c, "findings_count": len(uni_f)}
    checks_status["approval_and_human_check_gates"] = {"status": "FAIL" if app_f else "PASS", "reason": None if not app_f else f"{len(app_f)} finding(s)", "checked_rows": app_c, "findings_count": len(app_f)}

    b1 = len(findings)
    cov_ok, cov_rows = check_lesson_and_fk_coverage(data, findings, args.min_vocab, args.min_lessons)
    record_check("lesson_completeness_and_fk_coverage", cov_rows, b1)
    checks_status["coverage_thresholds"] = {
        "status": "PASS" if cov_ok else "FAIL",
        "reason": None if cov_ok else "Incomplete table counts, missing FK targets, or below min threshold",
        "checked_rows": sum(len(data.get(t, [])) for t in REQUIRED_TABLES),
        "findings_count": sum(1 for f in findings[b1:] if f.category.startswith("COVERAGE_")),
    }

    b2 = len(findings)
    m_rows = check_mock_exam_presets(data.get("mock_exam_presets", []), findings)
    record_check("mock_exam_presets_structural", m_rows, b2)

    b3 = len(findings)
    v_rows = check_vocabulary(data.get("vocabulary", []), findings)
    record_check("vocabulary_linguistic_and_sandhi", v_rows, b3)

    b4 = len(findings)
    gr_rows = check_grammar_and_reading(data, findings)
    record_check("grammar_and_reading_structural", gr_rows, b4)

    b5 = len(findings)
    hz_rows = check_hanzi_and_radicals(data, findings)
    record_check("hanzi_and_radicals_structural", hz_rows, b5)

    pub_eligible_rows: int | None = None
    if cat_obj is not None:
        b6 = len(findings)
        pub_eligible_rows = check_catalog_parity(data.get("vocabulary", []), cat_obj, findings)
        record_check("catalog_digest_and_receipt_parity", len(data.get("vocabulary", [])), b6)

    ced_metrics: dict[str, Any] | None = None
    if ced_trad is not None and ced_py is not None:
        b7 = len(findings)
        ced_metrics = check_cedict_vocabulary(data.get("vocabulary", []), ced_trad, ced_py, findings)
        record_check("cedict_headword_traditional_and_base_pinyin", ced_metrics["headwords_in_cedict"], b7)

    if sql_files is not None:
        b8 = len(findings)
        mig_c = check_flyway_migrations(sql_files, findings)
        if mig_c == 0:
            findings.append(AuditFinding("HIGH", "FLYWAY_COVERAGE", "migrations", "*", "No V8+ SQL migration files found to validate"))
        record_check("flyway_v8_sql_semicolon_safety", mig_c, b8)

    not_run = [{"name": k, **v} for k, v in checks_status.items() if v["status"] in ("NOT_RUN", "BLOCKED")]
    executed = [k for k, v in checks_status.items() if v["status"] in ("PASS", "FAIL")]

    sev_counts = {
        "HIGH": sum(1 for f in findings if f.severity == "HIGH"),
        "MEDIUM": sum(1 for f in findings if f.severity == "MEDIUM"),
        "LOW": sum(1 for f in findings if f.severity == "LOW"),
    }

    if len(findings) > 0 or not cov_ok:
        overall_status = "FAIL"
        exit_code = 1
    elif not_run:
        overall_status = "PARTIAL"
        exit_code = 2 if args.mode == "acceptance" else 0
    else:
        overall_status = "PASS"
        exit_code = 0

    coverage_matrix = {
        tbl: {
            "present_rows": len(data.get(tbl, [])),
            "structurally_checked_rows": len(data.get(tbl, [])),
            "scholarly_verification": "Requires external traceability register; automated rules cover deterministic format/OOV/etymology spot-checks only",
            "publication_receipt_digest_verified_rows": pub_eligible_rows if tbl == "vocabulary" and pub_eligible_rows is not None else "n/a",
            "ui_verified_rows": "NOT_ATTESTED_BY_OFFLINE_HARNESS",
        }
        for tbl in REQUIRED_TABLES
    }

    payload = {
        "schema_version": SCHEMA_VERSION,
        "tool_version": TOOL_VERSION,
        "checked_at_utc": datetime.now(timezone.utc).isoformat(),
        "mode": args.mode,
        "overall_status": overall_status,
        "acceptance_ready": overall_status == "PASS",
        "cedict_verification_scope": (
            "Headword Simplified->Traditional character mapping and tone-stripped base Pinyin parity only. "
            "Does NOT validate Vietnamese meanings, POS tags, full example sentence grammar/translation, grammar rules, or reading comprehension."
        ),
        "catalog_verification_scope": (
            "Validates catalog JSON schema, non-revocation, VOCAB_CONTENT_V2 digest parity, and capabilities ONLY. "
            "Cryptographic Ed25519 signature verification requires backend VocabularyPublicationAuthority."
        ),
        "inputs": inputs_meta,
        "cedict_metrics": ced_metrics,
        "counts": {k: len(v) for k, v in data.items()},
        "expected_checks": list(EXPECTED_CHECKS),
        "executed_checks": executed,
        "not_run_checks": not_run,
        "checks": checks_status,
        "coverage_matrix": coverage_matrix,
        "severity_summary": sev_counts,
        "finding_count": len(findings),
        "high_count": sev_counts["HIGH"],
        "unresolved_items": [asdict(f) for f in findings],
        "findings": [asdict(f) for f in findings],
    }
    emit_report(payload, args.out)
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
