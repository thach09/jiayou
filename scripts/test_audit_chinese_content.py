#!/usr/bin/env python3
"""Offline regression test suite for fail-closed audit_chinese_content.py."""

from __future__ import annotations

import base64
import gzip
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT_PATH = Path(__file__).resolve().parent / "audit_chinese_content.py"
sys.path.insert(0, str(SCRIPT_PATH.parent))
import audit_chinese_content as audit  # noqa: E402


def encode_b64url(obj: dict) -> str:
    raw = json.dumps(obj, ensure_ascii=False).encode("utf-8")
    return base64.urlsafe_b64encode(raw).decode("ascii").rstrip("=")


def build_valid_fixture(base: Path) -> tuple[Path, Path, Path, Path]:
    """Create a complete, self-consistent minimal offline fixture covering all 9 tables."""
    data_dir = base / "snapshot"
    data_dir.mkdir(parents=True, exist_ok=True)

    vocab_rows = [
        {
            "id": 820001,
            "word": "你好",
            "traditional": "你好",
            "pinyin": "nǐ hǎo",
            "han_viet": None,
            "part_of_speech": "Cụm chào hỏi",
            "meaning_vi": "Xin chào",
            "hsk_level": 1,
            "lesson_number": 1,
            "lesson_id": 810101,
            "example_zh": "你好，请问你叫什么名字？",
            "example_pinyin": "Nǐ hǎo, qǐngwèn nǐ jiào shénme míngzi?",
            "example_vi": "Xin chào, xin hỏi bạn tên là gì?",
            "review_status": "APPROVED",
            "needs_human_check": False,
        },
        {
            "id": 821241,
            "word": "冰箱",
            "traditional": "冰箱",
            "pinyin": "bīngxiāng",
            "han_viet": "Băng tương",
            "part_of_speech": "Danh từ",
            "meaning_vi": "Tủ lạnh",
            "hsk_level": 3,
            "lesson_number": 8,
            "lesson_id": 810101,
            "example_zh": "妈妈把牛奶放进冰箱里。",
            "example_pinyin": "Māma bǎ niúnǎi fàngjìn bīngxiāng lǐ.",
            "example_vi": "Mẹ đặt sữa bò vào trong tủ lạnh.",
            "review_status": "APPROVED",
            "needs_human_check": False,
        },
    ]

    tables = {
        "vocabulary": vocab_rows,
        "lessons": [{"id": 810101, "slug": "hsk1-l01", "title": "Bài 1", "curriculum_level": "HSK1"}],
        "grammar_rules": [
            {
                "id": 830001,
                "title": "Câu với 是",
                "structure": "A + 是 + B",
                "hsk_level": 1,
                "examples_json": json.dumps([{"zh": "我是学生。", "pinyin": "Wǒ shì xuésheng.", "vi": "Tôi là học sinh."}], ensure_ascii=False),
                "review_status": "APPROVED",
            }
        ],
        "grammar_exercises": [
            {
                "id": 840001,
                "grammar_rule_id": 830001,
                "exercise_type": "MULTIPLE_CHOICE",
                "question_text": "我 ___ 学生。",
                "options_json": json.dumps(["是", "在", "有", "不"], ensure_ascii=False),
                "correct_answer": "是",
                "explanation": "Dùng 是 để phán đoán.",
                "review_status": "APPROVED",
            }
        ],
        "reading_passages": [
            {
                "id": 850001,
                "lesson_id": None,
                "hsk_level": 1,
                "title": "Bài đọc 1",
                "passage_text": "你好，我是学生。",
                "translation_text": "Xin chào, tôi là học sinh.",
                "vocabulary_notes": "学生: học sinh",
                "questions_json": json.dumps([{"question": "我是谁？", "options": ["学生", "老师"], "answer": "学生"}], ensure_ascii=False),
                "review_status": "APPROVED",
            }
        ],
        "hanzi": [
            {
                "id": 860001,
                "character": "人",
                "traditional": "人",
                "pinyin": "rén",
                "han_viet": "Nhân",
                "decomposition": "Chữ tượng hình đơn.",
                "hsk_level": 1,
                "review_status": "APPROVED",
                "needs_human_check": False,
            }
        ],
        "radicals": [
            {"id": 870001, "radical": "亻", "stroke_count": 2, "name": "Nhân đứng", "meaning": "Người", "review_status": "APPROVED"}
        ],
        "kanji_radicals": [{"kanji_id": 860001, "radical_id": 870001}],
        "mock_exam_presets": [
            {
                "id": 880001,
                "hsk_level": 1,
                "maximum_score": 200,
                "passing_score": 120,
                "duration_minutes": 20,
                "sections_json": json.dumps({"LISTENING": 100, "READING": 100}),
                "review_status": "APPROVED",
                "needs_human_check": False,
            }
        ],
    }

    for name, rows in tables.items():
        (data_dir / f"db_{name}.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")

    # Build matching catalog.json
    receipts = {}
    for row in vocab_rows:
        pay = {
            "verificationId": f"ver-{row['id']}",
            "issuerId": "jiayou-local",
            "keyId": "fixture-key",
            "subject": {"contentDigest": audit.compute_vocab_digest_v2(row)},
            "capabilities": {"hanViet": row["han_viet"] is not None},
        }
        env = {"payload": encode_b64url(pay), "signature": "fixture"}
        receipts[f"local-fixture:vocabulary:{row['id']}"] = encode_b64url(env)

    cat_path = base / "catalog.json"
    cat_path.write_text(
        json.dumps(
            {
                "version": 1,
                "instanceId": "local-fixture",
                "keys": [{"keyId": "fixture-key"}],
                "inactiveIssuers": [],
                "revokedReceipts": [],
                "policy": {"decisionVersion": "editorial-20261201-v2"},
                "receipts": receipts,
            },
            indent=2,
        ),
        encoding="utf-8",
    )

    # Build valid cedict.txt.gz covering fixture words
    cedict_path = base / "cedict.txt.gz"
    with gzip.open(cedict_path, "wt", encoding="utf-8") as gz:
        gz.write("# CC-CEDICT fixture\n")
        gz.write("你好 你好 [ni3 hao3] /hello; hi/\n")
        gz.write("冰箱 冰箱 [bing1 xiang1] /refrigerator/\n")

    # Build valid migrations dir with V8 SQL
    mig_dir = base / "migrations"
    mig_dir.mkdir(exist_ok=True)
    (mig_dir / "V8__fixture_fixes.sql").write_text(
        "UPDATE public.vocabulary SET meaning_vi = 'Tủ lạnh' WHERE id = 821241;\n",
        encoding="utf-8",
    )
    return data_dir, cat_path, cedict_path, mig_dir


def run_cli(*args: str) -> tuple[int, dict, str]:
    proc = subprocess.run([sys.executable, str(SCRIPT_PATH), *args], capture_output=True)
    stdout = proc.stdout.decode("utf-8", errors="replace")
    stderr = proc.stderr.decode("utf-8", errors="replace")
    payload = json.loads(stdout)
    return proc.returncode, payload, stderr


class AuditHarnessFailClosedTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.tmp = Path(self._tmp.name)
        self.data_dir, self.cat_path, self.cedict_path, self.mig_dir = build_valid_fixture(self.tmp)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def test_valid_acceptance_fixture_passes(self) -> None:
        rc, out, _ = run_cli(
            "--mode", "acceptance",
            "--data-dir", str(self.data_dir),
            "--catalog", str(self.cat_path),
            "--cedict", str(self.cedict_path),
            "--migrations-dir", str(self.mig_dir),
        )
        self.assertEqual(rc, 0)
        self.assertEqual(out["overall_status"], "PASS")
        self.assertTrue(out["acceptance_ready"])
        self.assertEqual(out["finding_count"], 0)
        self.assertEqual(out["not_run_checks"], [])

    def test_repro_v8_shape_with_three_missing_paths_blocks_nonzero(self) -> None:
        rc, out, err = run_cli(
            "--data-dir", str(self.data_dir),
            "--catalog", str(self.tmp / "missing_catalog.json"),
            "--cedict", str(self.tmp / "missing_cedict.txt.gz"),
            "--migrations-dir", str(self.tmp / "missing_migrations"),
        )
        self.assertNotEqual(rc, 0)
        self.assertEqual(rc, 2)
        self.assertEqual(out["overall_status"], "BLOCKED")
        self.assertFalse(out["acceptance_ready"])
        self.assertEqual(len(out["blocked_reasons"]), 3)
        self.assertIn("missing_catalog.json", err)
        self.assertIn("missing_cedict.txt.gz", err)
        self.assertIn("missing_migrations", err)

    def test_missing_catalog_fails_closed(self) -> None:
        rc, out, _ = run_cli(
            "--data-dir", str(self.data_dir),
            "--catalog", str(self.tmp / "nope.json"),
            "--cedict", str(self.cedict_path),
            "--migrations-dir", str(self.mig_dir),
        )
        self.assertEqual(rc, 2)
        self.assertEqual(out["overall_status"], "BLOCKED")
        self.assertEqual(out["checks"]["catalog_digest_and_receipt_parity"]["status"], "BLOCKED")

    def test_corrupt_catalog_json_fails_closed(self) -> None:
        bad_cat = self.tmp / "bad_catalog.json"
        bad_cat.write_text("{broken json", encoding="utf-8")
        rc, out, _ = run_cli(
            "--data-dir", str(self.data_dir),
            "--catalog", str(bad_cat),
            "--cedict", str(self.cedict_path),
            "--migrations-dir", str(self.mig_dir),
        )
        self.assertEqual(rc, 2)
        self.assertEqual(out["overall_status"], "BLOCKED")
        self.assertEqual(out["inputs"]["catalog"]["status"], "INVALID")

    def test_catalog_missing_required_schema_fields_fails_closed(self) -> None:
        bad_schema = self.tmp / "bad_schema_catalog.json"
        bad_schema.write_text(json.dumps({"instanceId": "x"}), encoding="utf-8")
        rc, out, _ = run_cli(
            "--data-dir", str(self.data_dir),
            "--catalog", str(bad_schema),
            "--cedict", str(self.cedict_path),
            "--migrations-dir", str(self.mig_dir),
        )
        self.assertEqual(rc, 2)
        self.assertEqual(out["overall_status"], "BLOCKED")
        self.assertIn("missing required fields", out["inputs"]["catalog"]["error"])

    def test_missing_cedict_fails_closed(self) -> None:
        rc, out, _ = run_cli(
            "--data-dir", str(self.data_dir),
            "--catalog", str(self.cat_path),
            "--cedict", str(self.tmp / "nope.txt.gz"),
            "--migrations-dir", str(self.mig_dir),
        )
        self.assertEqual(rc, 2)
        self.assertEqual(out["overall_status"], "BLOCKED")
        self.assertEqual(out["inputs"]["cedict"]["status"], "INVALID")

    def test_corrupt_gzip_cedict_fails_closed(self) -> None:
        bad_gz = self.tmp / "bad_cedict.txt.gz"
        bad_gz.write_bytes(b"not a gzip stream at all")
        rc, out, _ = run_cli(
            "--data-dir", str(self.data_dir),
            "--catalog", str(self.cat_path),
            "--cedict", str(bad_gz),
            "--migrations-dir", str(self.mig_dir),
        )
        self.assertEqual(rc, 2)
        self.assertEqual(out["overall_status"], "BLOCKED")

    def test_empty_or_unparseable_cedict_fails_closed(self) -> None:
        empty_gz = self.tmp / "unparseable_cedict.txt.gz"
        with gzip.open(empty_gz, "wt", encoding="utf-8") as gz:
            gz.write("# Only comments\ncompletely invalid line without cedict brackets\n")
        rc, out, _ = run_cli(
            "--data-dir", str(self.data_dir),
            "--catalog", str(self.cat_path),
            "--cedict", str(empty_gz),
            "--migrations-dir", str(self.mig_dir),
        )
        self.assertEqual(rc, 2)
        self.assertEqual(out["overall_status"], "BLOCKED")
        self.assertIn("0 valid CC-CEDICT", out["inputs"]["cedict"]["error"])

    def test_missing_migrations_dir_and_empty_migrations_fail_closed(self) -> None:
        rc1, out1, _ = run_cli(
            "--data-dir", str(self.data_dir),
            "--catalog", str(self.cat_path),
            "--cedict", str(self.cedict_path),
            "--migrations-dir", str(self.tmp / "no_such_dir"),
        )
        self.assertEqual(rc1, 2)
        self.assertEqual(out1["overall_status"], "BLOCKED")

        empty_mig = self.tmp / "empty_mig"
        empty_mig.mkdir()
        rc2, out2, _ = run_cli(
            "--data-dir", str(self.data_dir),
            "--catalog", str(self.cat_path),
            "--cedict", str(self.cedict_path),
            "--migrations-dir", str(empty_mig),
        )
        self.assertEqual(rc2, 2)
        self.assertEqual(out2["overall_status"], "BLOCKED")

    def test_missing_snapshot_table_file_fails_closed(self) -> None:
        (self.data_dir / "db_mock_exam_presets.json").unlink()
        rc, out, _ = run_cli(
            "--data-dir", str(self.data_dir),
            "--catalog", str(self.cat_path),
            "--cedict", str(self.cedict_path),
            "--migrations-dir", str(self.mig_dir),
        )
        self.assertEqual(rc, 2)
        self.assertEqual(out["overall_status"], "BLOCKED")
        self.assertIn("db_mock_exam_presets.json", out["inputs"]["corpus"]["error"])

    def test_required_check_not_run_blocks_acceptance_even_when_zero_findings(self) -> None:
        # Omit --migrations-dir in acceptance mode -> cannot return PASS
        rc, out, _ = run_cli(
            "--mode", "acceptance",
            "--data-dir", str(self.data_dir),
            "--catalog", str(self.cat_path),
            "--cedict", str(self.cedict_path),
        )
        self.assertEqual(rc, 2)
        self.assertEqual(out["finding_count"], 0)
        self.assertNotEqual(out["overall_status"], "PASS")
        self.assertEqual(out["checks"]["flyway_v8_sql_semicolon_safety"]["status"], "BLOCKED")

        # Structural mode omitting optional inputs reports PARTIAL, not PASS
        rc_s, out_s, _ = run_cli("--mode", "structural", "--data-dir", str(self.data_dir))
        self.assertEqual(rc_s, 0)
        self.assertEqual(out_s["finding_count"], 0)
        self.assertEqual(out_s["overall_status"], "PARTIAL")
        self.assertFalse(out_s["acceptance_ready"])
        self.assertEqual(len(out_s["not_run_checks"]), 3)

    def test_insufficient_coverage_fails_even_with_valid_rows(self) -> None:
        rc, out, _ = run_cli(
            "--mode", "acceptance",
            "--data-dir", str(self.data_dir),
            "--catalog", str(self.cat_path),
            "--cedict", str(self.cedict_path),
            "--migrations-dir", str(self.mig_dir),
            "--min-vocab", "1179",
        )
        self.assertEqual(rc, 1)
        self.assertEqual(out["overall_status"], "FAIL")
        self.assertEqual(out["checks"]["coverage_thresholds"]["status"], "FAIL")

        # Also low CC-CEDICT match ratio fails even if gzip parses validly
        unrelated_gz = self.tmp / "unrelated_cedict.txt.gz"
        with gzip.open(unrelated_gz, "wt", encoding="utf-8") as gz:
            gz.write("測試 测试 [ce4 shi4] /test/\n")
        rc_cov, out_cov, _ = run_cli(
            "--mode", "acceptance",
            "--data-dir", str(self.data_dir),
            "--catalog", str(self.cat_path),
            "--cedict", str(unrelated_gz),
            "--migrations-dir", str(self.mig_dir),
        )
        self.assertEqual(rc_cov, 1)
        self.assertEqual(out_cov["overall_status"], "FAIL")
        self.assertEqual(out_cov["checks"]["cedict_headword_traditional_and_base_pinyin"]["status"], "FAIL")

    def test_real_defects_fail_across_severities(self) -> None:
        # 1) MEDIUM-only grammar capitalization defect must STILL return exit=1 FAIL
        gr = json.loads((self.data_dir / "db_grammar_rules.json").read_text(encoding="utf-8"))
        gr[0]["examples_json"] = json.dumps([{"zh": "我学汉语。", "pinyin": "Wǒ xué hànyǔ.", "vi": "Tôi học tiếng Trung."}], ensure_ascii=False)
        (self.data_dir / "db_grammar_rules.json").write_text(json.dumps(gr, ensure_ascii=False), encoding="utf-8")
        rc, out, _ = run_cli(
            "--mode", "acceptance",
            "--data-dir", str(self.data_dir),
            "--catalog", str(self.cat_path),
            "--cedict", str(self.cedict_path),
            "--migrations-dir", str(self.mig_dir),
        )
        self.assertEqual(rc, 1)
        self.assertEqual(out["overall_status"], "FAIL")
        self.assertGreater(out["severity_summary"]["MEDIUM"], 0)
        self.assertEqual(out["high_count"], 0)

        # 2) Unquoted semicolon in V8 migration fails
        (self.mig_dir / "V8__fixture_fixes.sql").write_text(
            "UPDATE public.vocabulary SET meaning_vi = 'a; b' WHERE id = 821241;\n",
            encoding="utf-8",
        )
        rc2, out2, _ = run_cli(
            "--mode", "acceptance",
            "--data-dir", str(self.data_dir),
            "--catalog", str(self.cat_path),
            "--cedict", str(self.cedict_path),
            "--migrations-dir", str(self.mig_dir),
        )
        self.assertEqual(rc2, 1)
        self.assertTrue(any(f["category"] == "FLYWAY_SEMICOLON" for f in out2["findings"]))

    def test_output_contains_no_sensitive_credential_tokens(self) -> None:
        rc, out, err = run_cli(
            "--mode", "acceptance",
            "--data-dir", str(self.data_dir),
            "--catalog", str(self.cat_path),
            "--cedict", str(self.cedict_path),
            "--migrations-dir", str(self.mig_dir),
        )
        self.assertEqual(rc, 0)
        serialized = (json.dumps(out) + err).lower()
        for sensitive in ("jdbc:postgresql://", "jwt_secret", "migration_password", "bearer ", "set-cookie"):
            self.assertNotIn(sensitive, serialized)


    def test_v9_academic_regression_checks_trigger(self):
        data = {
            "vocabulary": [
                {
                    "id": 821225,
                    "word": "饱",
                    "example_zh": "妈妈做的牛肉面非常好吃，我吃了一大碗就饱了。",
                    "example_pinyin": "Zǎoshang chī le yí dà wǎn miàntiáo, xiànzài dōu hěn bǎo.",
                    "example_vi": "Mì bò mẹ nấu rất ngon.",
                    "meaning_vi": "No",
                },
                {
                    "id": 821399,
                    "word": "卡",
                    "han_viet": None,
                    "meaning_vi": "Thẻ",
                },
                {
                    "id": 821567,
                    "word": "信用卡",
                    "han_viet": "Tín dụng tạp",
                    "meaning_vi": "Thẻ tín dụng",
                },
            ],
            "grammar_rules": [
                {"id": 830012, "notes": 'VD: hỏi \\"What do you want?\\"'},
                {"id": 830025, "examples": [{"zh": "x", "pinyin": "Zhè qǐ bú shì yígè jīhuì ma?", "vi": "x"}]},
            ],
            "grammar_exercises": [
                {"id": 840021, "question_text": 'Dịch câu \\"Hôm nay trời không lạnh\\":'},
            ],
            "radicals": [
                {"id": 870019, "name": "Song nhân / Chim chích (双人旁 shuāngrénpáng)"},
                {"id": 870028, "name": "走 (Tẩu - zǒuzìpáng / 走字旁)"},
            ],
        }
        findings = []
        acc_mod = __import__("scripts.audit_chinese_content", fromlist=["check_hanzi_and_radicals"])
        acc_mod.check_hanzi_and_radicals(data, findings)
        cats = {f.category for f in findings}
        self.assertIn("EXAMPLE_PINYIN_MISMATCH", cats)
        self.assertIn("LOANWORD_HV_INCONSISTENT", cats)
        self.assertIn("ESCAPED_QUOTE_ARTIFACT", cats)
        self.assertIn("PINYIN_SPACING", cats)
        self.assertIn("RADICAL_NAME", cats)


if __name__ == "__main__":
    unittest.main()
