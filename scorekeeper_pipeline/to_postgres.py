"""Copy a restored local CourtSide MySQL database to a fresh PostgreSQL database."""
import argparse
from collections import Counter
import json
import os
from pathlib import Path

from psycopg import sql

from scorekeeper_pipeline import database as db
from scorekeeper_remote.repository import SQLRepository

TABLES = ('games', 'players', 'participation_snapshots', 'game_participation',
          'events', 'event_lineup_snapshots', 'event_lineup_members',
          'remote_uploads', 'remote_game_details', 'remote_audit', 'remote_publication')
FLAGS = {'is_voided', 'is_guest', 'roster_managed', 'deleted', 'finished', 'stats_complete'}


def copy_table(source, dest, name):
    source.execute(f'SELECT * FROM {name}')
    rows = list(source.fetchall())
    columns = [c[0] for c in source.description]
    table = sql.Identifier(name)
    dest.execute(sql.SQL('SELECT * FROM {} LIMIT 0').format(table))
    if set(columns) != {c.name for c in dest.description}:
        raise ValueError(f'Unexpected columns in {name}')
    fields = sql.SQL(',').join(map(sql.Identifier, columns))
    with dest.copy(sql.SQL('COPY {} ({}) FROM STDIN').format(table, fields)) as stream:
        for row in rows:
            for key in FLAGS.intersection(row):
                if row[key] not in (0, 1):
                    raise ValueError(f'Invalid flag in {name}')
                row[key] = bool(row[key])
            stream.write_row(tuple(row[k] for k in columns))
    dest.execute(sql.SQL('SELECT * FROM {}').format(table))

    def contents(records):
        return Counter(tuple(r[k] for k in columns) for r in records)

    if contents(rows) != contents(dest.fetchall()):
        raise ValueError(f'Row comparison failed for {name}')
    return len(rows)


def transfer(source, target, reference, *, apply=False):
    if source.host != '127.0.0.1' or source.postgres_url or not target.postgres_url:
        raise ValueError('Restore the MySQL dump into a dedicated loopback instance first')
    schema = (Path(__file__).resolve().parents[1]/'sql'/'postgres.sql').read_text(encoding='utf8')
    with db.connect(source) as mysql, db.connect(target) as pg:
        with mysql.cursor() as src, pg.cursor() as dest:
            src.execute("SET time_zone = '+00:00'")
            src.execute('START TRANSACTION WITH CONSISTENT SNAPSHOT, READ ONLY')
            src.execute('SHOW TABLES')
            if {next(iter(r.values())) for r in src.fetchall()} != set(TABLES):
                raise ValueError('Expected exactly the CourtSide tables')
            dest.execute("SET LOCAL search_path TO public")
            dest.execute("SELECT 1 FROM information_schema.tables WHERE table_schema='public' LIMIT 1")
            if dest.fetchone():
                raise ValueError('Destination must be empty')
            dest.execute(schema.replace('CREATE TABLE IF NOT EXISTS', 'CREATE TABLE'))
            dest.execute('DELETE FROM remote_publication WHERE singleton=1')
            counts = {name: copy_table(src, dest, name) for name in TABLES}
            if counts['remote_publication'] != 1:
                raise ValueError('Invalid publication state')
            dest.execute("SELECT setval(pg_get_serial_sequence('remote_audit','audit_id'), "
                         "COALESCE(MAX(audit_id),0)+1,false) FROM remote_audit")
        snapshot = SQLRepository(target).snapshot(pg, in_transaction=True)
        for key in ('schema_version', 'revision', 'games', 'roster'):
            if snapshot[key] != reference[key]:
                raise ValueError(f'Public snapshot mismatch in {key}')
        if not apply:
            pg.rollback()
        return counts


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--snapshot', required=True, type=Path)
    parser.add_argument('--apply', action='store_true', help='Commit after all comparisons pass')
    args = parser.parse_args()
    source = db.Config(host='127.0.0.1', port=int(os.environ['MYSQL_PORT']),
                       database=os.environ['MYSQL_DATABASE'], user=os.environ['MYSQL_USER'],
                       password=os.environ['MYSQL_PASSWORD'])
    target = db.postgres_config(db.postgres_url_from_env() or '')
    counts = transfer(source, target, json.loads(args.snapshot.read_text(encoding='utf-8-sig')),
                      apply=args.apply)
    print('Committed' if args.apply else 'Dry run rolled back', counts)


if __name__ == '__main__':
    main()
