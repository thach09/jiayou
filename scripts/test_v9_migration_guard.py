"""Real PostgreSQL/Flyway regression. Creates only uniquely labelled disposable resources.

Run: python scripts/test_v9_migration_guard.py --evidence-dir <new-dir>
      --baseline-dir <V1..V8-dir> --diff-register <ERROR-DIFF-REGISTER.csv>
No live database, key, catalog, Docker daemon startup or history repair is used.
"""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import secrets
import shutil
import subprocess
import time
import uuid

ROOT = Path(__file__).resolve().parents[1]
TARGET = '766bda6f-10ad-4b4c-824f-b565af289196'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--evidence-dir', type=Path, required=True)
    parser.add_argument('--baseline-dir', type=Path, required=True)
    parser.add_argument('--diff-register', type=Path, required=True)
    args = parser.parse_args()
    out = args.evidence_dir.resolve()
    out.mkdir(parents=True, exist_ok=False)
    sql_dir = out / 'migrations'
    sql_dir.mkdir()
    for version in range(1, 9):
        source, = args.baseline_dir.glob(f'V{version}__*.sql')
        shutil.copy2(source, sql_dir / source.name)
    predecessor = json.loads((ROOT / 'curriculum/jiayou-reviewed-curriculum/V8-MANIFEST.json').read_text())
    for item in predecessor['baselineDependencies']['curriculumMigrationsRequiredBeforeV8']:
        assert hashlib.sha256((sql_dir / item['file']).read_bytes()).hexdigest() == item['sha256']
    assert hashlib.sha256((sql_dir / 'V8__master_content_audit_fixes.sql').read_bytes()).hexdigest() == predecessor['sha256']
    migration = ROOT / 'curriculum/jiayou-reviewed-curriculum/migrations/V9__independent_academic_fixes.sql'
    shutil.copy2(migration, sql_dir / migration.name)
    token = 'jiayou-v9-safety-' + uuid.uuid4().hex[:12]
    pg = token + '-pg'
    password = secrets.token_urlsafe(32)
    label = 'jiayou.safety-owner=' + token
    results = {'owner': token, 'cases': {}, 'migration_sha256': hashlib.sha256(migration.read_bytes()).hexdigest()}

    def run(command, input=None, check=True):
        p = subprocess.run(command, input=input, capture_output=True, text=True, encoding='utf-8')
        if check and p.returncode:
            raise RuntimeError(p.stdout + p.stderr)
        return p

    def sql(query, db='jiayou_local', user='jiayou_migrator', check=True):
        return run(['docker', 'exec', '-i', pg, 'psql', '-X', '-At', '-v', 'ON_ERROR_STOP=1', '-U', user, '-d', db], query, check)

    def flyway(name, command='migrate', target=None, db='jiayou_local', user='jiayou_migrator', bootstrap=False, check=True):
        location = ROOT / 'backend/src/main/resources/db/jiayou-production' if bootstrap else sql_dir
        cmd = ['docker', 'run', '--rm', '--label', label, '--network', token,
               '-e', 'FLYWAY_PASSWORD=' + password, '-v', str(location) + ':/migrations:ro',
               'flyway/flyway:10-alpine', '-url=jdbc:postgresql://' + pg + ':5432/' + db,
               '-user=' + user, '-locations=filesystem:/migrations', '-cleanDisabled=true', '-baselineOnMigrate=false',
               '-schemas=' + ('public' if bootstrap else 'jiayou_curriculum'),
               '-defaultSchema=' + ('public' if bootstrap else 'jiayou_curriculum')]
        if bootstrap:
            cmd += ['-table=jiayou_schema_history', '-placeholders.jiayouTargetId=' + TARGET]
        if target:
            cmd += ['-target=' + str(target)]
        p = run(cmd + [command], check=False)
        (out / (name + '.log')).write_text(p.stdout + p.stderr, encoding='utf-8')
        if check and p.returncode:
            raise RuntimeError(name + ': ' + p.stdout + p.stderr)
        return p

    def snapshot(db='jiayou_local'):
        tables = sql("SELECT tablename FROM pg_tables WHERE schemaname='public' ORDER BY tablename;", db).stdout.splitlines()
        parts = [f"'{t}',(SELECT coalesce(jsonb_agg(x ORDER BY to_jsonb(x)::text),'[]') FROM public.{t} x)" for t in tables]
        # PostgreSQL limits function arguments to 100; join small JSON objects.
        objects = ['jsonb_build_object(' + ','.join(parts[i:i + 40]) + ')' for i in range(0, len(parts), 40)]
        return json.loads(sql('SELECT ' + ' || '.join(objects) + ';', db).stdout)

    def assert_no_updates(db='jiayou_local'):
        assert sql('SELECT is_called FROM safety_update_attempts;', db).stdout.strip() == 'f', 'Content UPDATE reached before guard rejection'

    def reset(db='jiayou_local'):
        sql(f'DROP DATABASE IF EXISTS {db}; CREATE DATABASE {db} TEMPLATE safety_baseline OWNER jiayou_migrator;', 'postgres')

    try:
        run(['docker', 'network', 'create', '--label', label, token])
        run(['docker', 'run', '-d', '--name', pg, '--label', label, '--network', token,
             '--tmpfs', '/var/lib/postgresql/data',
             '-e', 'POSTGRES_USER=jiayou_migrator', '-e', 'POSTGRES_PASSWORD=' + password,
             '-e', 'POSTGRES_DB=jiayou_local', 'postgres:16.16-alpine3.24'])
        for _ in range(60):
            # TCP avoids the temporary socket-only server used by image initialization.
            if run(['docker', 'exec', pg, 'pg_isready', '-h', '127.0.0.1', '-U', 'jiayou_migrator', '-d', 'jiayou_local'], check=False).returncode == 0:
                break
            time.sleep(0.5)
        assert sql("SELECT count(*) FROM pg_tables WHERE schemaname='public';").stdout.strip() == '0'
        sql(f"CREATE ROLE jiayou_operator; CREATE ROLE jiayou_runtime; CREATE ROLE jiayou_wrong LOGIN SUPERUSER PASSWORD '{password}';")
        flyway('bootstrap-v1-v2', bootstrap=True)
        flyway('curriculum-v1-v8', target=8)
        sql("""
INSERT INTO users(id,email,password_hash,full_name,role_id) VALUES(990001,'safety.learner@jiayou.test','synthetic-unusable','Safety learner',(SELECT id FROM roles WHERE name='ROLE_USER'));
INSERT INTO srs_reviews(user_id,vocabulary_id,due_date,repetitions) VALUES(990001,820379,'2026-12-03',7);
INSERT INTO character_mastery(user_id,target_type,target_key,mastery_score,practice_count) VALUES(990001,'HANZI','学',80,10);
INSERT INTO streaks(user_id,current_streak,longest_streak,last_active_date) VALUES(990001,14,21,'2026-12-02');
INSERT INTO study_activities(user_id,activity_date,source,item_count,correct_count) VALUES(990001,'2026-12-02','FLASHCARD',10,9);
INSERT INTO vocab_notebooks(id,user_id,title) VALUES(990001,990001,'Safety fixture');
INSERT INTO vocab_notebook_items(notebook_id,vocabulary_id,custom_note) VALUES(990001,820379,'Preserve this mapping');
INSERT INTO learning_attempts(id,user_id,activity_type,content_ref,result,module) VALUES('14d6d811-65d6-4a47-b233-f49d67d34247',990001,'FLASHCARD','820379','CORRECT','VOCAB');
CREATE SEQUENCE safety_update_attempts MINVALUE 0 START 0;
CREATE FUNCTION safety_track_update() RETURNS trigger LANGUAGE plpgsql AS $$ BEGIN PERFORM nextval('public.safety_update_attempts'); RETURN NEW; END $$;
""")
        for table in ['vocabulary', 'grammar_rules', 'grammar_exercises', 'radicals']:
            sql(f'CREATE TRIGGER safety_track BEFORE UPDATE ON public.{table} FOR EACH ROW EXECUTE FUNCTION safety_track_update();')
        sql('CREATE DATABASE safety_baseline TEMPLATE jiayou_local OWNER jiayou_migrator;', 'postgres')
        before = snapshot()
        (out / 'baseline-snapshot.json').write_text(json.dumps(before, ensure_ascii=False), encoding='utf-8')
        # Constraints are checked on the real schema without altering it.
        constraints = sql("SELECT conname,pg_get_constraintdef(oid) FROM pg_constraint WHERE conrelid='public.jiayou_database_identity'::regclass ORDER BY conname;").stdout
        (out / 'identity-constraints.log').write_text(constraints, encoding='utf-8')
        for name, query, message in [
            ('null-constraint', 'UPDATE public.jiayou_database_identity SET target_id=NULL;', 'not-null constraint'),
            ('duplicate-constraint', 'INSERT INTO public.jiayou_database_identity SELECT * FROM public.jiayou_database_identity;', 'duplicate key'),
            ('false-singleton-constraint', 'UPDATE public.jiayou_database_identity SET singleton=false;', 'check constraint')]:
            p = sql(query, check=False)
            assert p.returncode and message in p.stderr, name
            (out / (name + '.log')).write_text(p.stderr, encoding='utf-8')
            assert snapshot() == before
            results['cases'][name] = 'PASS (real schema unchanged)'
        for name, setup, db, user, expected in [
            ('missing-identity', 'DELETE FROM public.jiayou_database_identity;', 'jiayou_local', 'jiayou_migrator', 'expected exactly one database identity'),
            ('wrong-identity', "UPDATE public.jiayou_database_identity SET target_id='00000000-0000-0000-0000-000000000001';", 'jiayou_local', 'jiayou_migrator', 'outside local jiayou_local target'),
            ('wrong-role', '', 'jiayou_local', 'jiayou_wrong', 'outside local jiayou_local target'),
            ('wrong-database', '', 'safety_wrong_database', 'jiayou_migrator', 'outside local jiayou_local target')]:
            reset(db)
            if setup:
                sql(setup, db)
            pre = snapshot(db)
            pre_history = sql('SELECT row_to_json(x) FROM jiayou_curriculum.flyway_schema_history x ORDER BY installed_rank;', db).stdout
            p = flyway(name, db=db, user=user, check=False)
            assert p.returncode and expected in (p.stdout + p.stderr), name
            assert snapshot(db) == pre, name + ' mutated public data'
            assert sql('SELECT row_to_json(x) FROM jiayou_curriculum.flyway_schema_history x ORDER BY installed_rank;', db).stdout == pre_history
            assert_no_updates(db)
            history = sql('SELECT version,checksum,success FROM jiayou_curriculum.flyway_schema_history ORDER BY installed_rank;', db).stdout
            (out / (name + '-history.log')).write_text(history, encoding='utf-8')
            assert sql("SELECT count(*) FROM jiayou_curriculum.flyway_schema_history WHERE version='9';", db).stdout.strip() == '0'
            results['cases'][name] = 'PASS (guard error, zero UPDATE attempts, full public snapshot preserved, no V9 history)'
        # Exercise the actual guard with NULL/multiple rows in an isolated shadow schema,
        # never by dropping constraints on public.jiayou_database_identity.
        reset()
        sql('CREATE SCHEMA safety_guard_fixture; CREATE TABLE safety_guard_fixture.identity(target_id uuid);')
        guard = migration.read_text(encoding='utf-8').split('UPDATE public.radicals')[0]
        guard = guard.replace('public.jiayou_database_identity', 'safety_guard_fixture.identity')
        for name, values, expected in [
            ('null-guard-shadow', '(NULL)', 'outside local jiayou_local target'),
            ('multiple-guard-shadow', f"('{TARGET}'),('{TARGET}')", 'expected exactly one database identity')]:
            sql('TRUNCATE safety_guard_fixture.identity; INSERT INTO safety_guard_fixture.identity VALUES ' + values + ';')
            p = sql(guard, check=False)
            assert p.returncode and expected in p.stderr
            (out / (name + '.log')).write_text(p.stderr, encoding='utf-8')
            assert_no_updates()
            results['cases'][name] = 'PASS (actual guard, isolated shadow table)'
        reset()
        before = snapshot()
        flyway('valid-v9')
        after = snapshot()
        expected = {}
        for row in csv.DictReader(args.diff_register.open(encoding='utf-8-sig', newline='')):
            expected[(row['table_name'], int(row['row_id']), row['field_name'])] = row['after_value']
        actual = {}
        for table, rows in before.items():
            assert len(rows) == len(after[table]), table + ' count changed'
            old = {json.dumps(r.get('id', r), sort_keys=True): r for r in rows}
            new = {json.dumps(r.get('id', r), sort_keys=True): r for r in after[table]}
            assert old.keys() == new.keys(), table + ' mapping changed'
            for key, row in old.items():
                for field, value in row.items():
                    changed = new[key][field]
                    if value != changed:
                        actual[(table, row['id'], field)] = changed
        assert actual.keys() == expected.keys(), (actual.keys() ^ expected.keys())
        for key, value in actual.items():
            assert (value is None and expected[key] in ('<NULL>', 'NULL', '')) or value == expected[key], (key, value, expected[key])
        assert len(actual) == 17 and len({(t, i) for t, i, f in actual}) == 16
        snapdir = out / 'post-v9-snapshot'
        snapdir.mkdir()
        for table, rows in after.items():
            (snapdir / ('db_' + table + '.json')).write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding='utf-8')
        flyway('validate-v9', command='validate')
        p = flyway('idempotent-v9')
        assert 'No migration necessary' in p.stdout
        assert snapshot() == after
        history = sql('SELECT version,script,checksum,success FROM jiayou_curriculum.flyway_schema_history ORDER BY installed_rank;').stdout
        (out / 'valid-history.log').write_text(history, encoding='utf-8')
        assert sql("SELECT count(*) FROM jiayou_curriculum.flyway_schema_history WHERE version='9' AND success;").stdout.strip() == '1'
        results['cases']['valid-target'] = 'PASS (16 rows / 17 field edits; all other public data, learner fixtures, counts and mappings preserved)'
        results['cases']['validate-idempotency'] = 'PASS (validate; second migrate applies zero; one successful V9 history row)'
        results['status'] = 'PASS'
    except BaseException as exc:
        results['status'] = 'FAIL'
        results['error_type'] = type(exc).__name__
        raise
    finally:
        # Ownership must match before removing exactly the resources this run created.
        for kind, name in [('container', pg), ('network', token)]:
            p = run(['docker', kind, 'inspect', '--format', '{{index .Labels "jiayou.safety-owner"}}' if kind == 'network' else '{{index .Config.Labels "jiayou.safety-owner"}}', name], check=False)
            if p.returncode == 0 and p.stdout.strip() == token:
                run(['docker', kind, 'rm', *(['-f', '-v'] if kind == 'container' else []), name])
        results['cleanup'] = 'Owned disposable container/network removed; no named volumes or host ports created'
        (out / 'result.json').write_text(json.dumps(results, indent=2), encoding='utf-8')
    print(json.dumps(results, indent=2))


if __name__ == '__main__':
    main()
