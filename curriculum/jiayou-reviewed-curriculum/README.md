# Jiayou Reviewed Curriculum Artifact — V8 (`jiayou_curriculum`)

## Lineage Identity & Baseline Dependencies

- **Artifact**: `curriculum/jiayou-reviewed-curriculum/migrations/V8__master_content_audit_fixes.sql` (`60,582` bytes, SHA-256 `0c1615b665354d44f78d43013c9fbf1f0c1c697950ae94596f73b417d1478b81`).
- **Target Flyway Lineage**: Schema `jiayou_curriculum` / history table `jiayou_curriculum.flyway_schema_history` in database `jiayou_local` (`target_id = 766bda6f-10ad-4b4c-824f-b565af289196`), executed as role `jiayou_migrator`.
- **Distinct from Backend Paths**: Does **not** belong in `backend/src/main/resources/db/migration/`, `db/migration-staging/` (which contains an unrelated `V8__hsk2_standard_course_and_approve_all_curriculum.sql`), or `db/jiayou-production/`. Do **not** alter `FlywayLocationsConfigTest` or historical SQL checksums.
- **Reproducibility Boundary**: A fresh Git checkout alone **cannot** build `jiayou_curriculum` from an empty DB because baseline curriculum migrations `V1..V7` reside externally outside Git (`V8-MANIFEST.json` records their exact filenames and SHA-256 digests). Provision `V1..V7` externally alongside this `V8` file before running Flyway from scratch.

## Preconditions

1. Database bootstrapped through `jiayou-production` (`V1..V2`, schema `public.jiayou_schema_history`), `public.jiayou_database_identity.target_id = '766bda6f-10ad-4b4c-824f-b565af289196'`, and roles `jiayou_operator`, `jiayou_migrator`, `jiayou_runtime` present.
2. `jiayou_curriculum.flyway_schema_history` cleanly at version `7` matching `V1..V7` SHA-256 digests.
3. Logical `pg_dump --no-owner --no-privileges` backup captured prior to apply.

## Apply Order & Expected Mutations

1. Place `V1..V7` and `V8__master_content_audit_fixes.sql` in a read-only Flyway SQL mount.
2. Run Flyway (`flyway/flyway:10-alpine`) as `-user=jiayou_migrator` against `-schemas=jiayou_curriculum -defaultSchema=jiayou_curriculum -cleanDisabled=true -baselineOnMigrate=false migrate`.
3. Run Flyway `migrate` a second time to verify idempotency (`Schema "jiayou_curriculum" is up to date. No migration necessary.`) and `info`.
4. Expected changes: **399** field edits across **238** distinct rows (`vocabulary`: 208 rows/356 edits, `grammar_rules`: 18/20, `reading_passages`: 6/17, `hanzi`: 2/2, `kanji_radicals`: 2/2, `radicals`: 1/1, `grammar_exercises`: 1/1).

## Postconditions, Validation & Catalog Rebuild

- Verify counts: `vocabulary=1179`, `lessons=64`, `hanzi=75`, `radicals=25`, `kanji_radicals=47`, `grammar_rules=42`, `grammar_exercises=90`, `reading_passages=9`, `mock_exam_presets=6`, and all `public.users`, `srs_reviews`, `character_mastery`, `learning_attempts`, `vocab_notebooks` rows preserved.
- Re-sign externalized publication catalog receipts (`catalog.json` + content-addressed `objects/`) for the 208 modified vocabulary rows using the operator's external Ed25519 key (never committed to Git). Verify all `1,179` receipts directly through backend `VocabularyPublicationAuthority` plus tamper/revocation fail-closed tests.
- Run fail-closed corpus validation:
  `python scripts/audit_chinese_content.py --mode acceptance --data-dir <snapshot_dir> --catalog <catalog.json> --cedict <cedict.txt.gz> --migrations-dir <merged_V1_V8_dir> --min-vocab 1179 --min-lessons 64`

## User-Safe Recovery Plan

1. Keep pre-V8 `pg_dump`, pre-V8 `catalog.json` (`catalog.pre-v8.json`) + `objects/`, and pre-V8 compose overlay.
2. Never drop/recreate the PostgreSQL data volume or `public.users`. To roll back content if needed in a maintenance window: stop `backend`, restore the pre-V8 dump into a clean staging DB or restore catalog + V7 data while preserving any newer learner `users`/`srs_reviews`/`character_mastery` deltas, then restart `backend` pointing to `catalog.pre-v8.json`.

## V9 — Independent Academic Double-Check Fixes (`V9__independent_academic_fixes.sql`)

- Applied incrementally on top of immutable `V8__master_content_audit_fixes.sql` (`sha256: 0c1615b665354d44f78d43013c9fbf1f0c1c697950ae94596f73b417d1478b81`).
- Manifest: [`V9-MANIFEST.json`](V9-MANIFEST.json).
- Current safety-patched artifact: **3,769 bytes**, SHA-256 `56a1a99affbfcb37f015fb8f669b5b10775df1b4c7f54391b376943baca40e3a`. This byte digest is distinct from the Flyway history checksum (`-1329339752` in the fresh disposable rehearsal).
- The leading guard uses `SELECT INTO STRICT` to reject missing/multiple identities and `IS DISTINCT FROM` to reject NULL/wrong target, database or role before any content UPDATE. The real identity schema also prevents NULL targets and multiple rows through NOT NULL, singleton CHECK and primary-key constraints.
- Updates 16 rows across `vocabulary` (10), `grammar_rules` (3), `grammar_exercises` (1), and `radicals` (2).
- Safety-patch verification (2026-12-03): real PostgreSQL negative cases, V1..V2 + curriculum V1..V8 bootstrap, V9 apply, validate, idempotency, exact 16-row/17-field reconciliation and learner preservation passed. Re-run with `python scripts/test_v9_migration_guard.py --evidence-dir <new-output-dir> --baseline-dir <supported-V1-V8-dir> --diff-register <ERROR-DIFF-REGISTER.csv>`.
- Current evidence: `D:/GitHub/jiayou-academic-reverification-20261203/safety-patch-20261203/SAFETY-PATCH-REPORT.md`. Earlier `rehearsal_logs/` and `rehearsal_migrations_v1_v9/` remain historical evidence for the pre-patch bytes; use the current artifact and the new report together. User stack was read-only checked at V8; V9 was not applied there. Do not edit an applied migration or use Flyway repair to reconcile checksums.
- Publication catalog notice: candidate catalog verified in `D:/GitHub/jiayou-academic-reverification-20261203/local-publication-candidate/catalog.json`; live `local-publication/catalog.json` requires operator re-signing of the 10 updated `vocabulary` IDs if V9 is promoted (`PENDING_LIVE_RESIGN_IF_V9_APPLIED`).
- This guard patch preserves the SQL content payload byte-for-byte, so it does not require re-signing the existing V9 candidate catalog. The publication notice above concerns promoting V9 content from the live V8 baseline.
