"""Run shared database contracts in a fresh loopback-only PostgreSQL cluster."""
import os
from pathlib import Path
import secrets
import socket
import subprocess
import sys
import tempfile
import unittest
import uuid

import psycopg

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scorekeeper_pipeline import database as D
from scorekeeper_remote.repository import SQLRepository
from test_mysql_integration import MySQLTests
from test_remote_mysql import RemoteMySQLTests
from test_remote_api import upload, csv_text


class IsolatedPostgres:
    __unittest_skip__ = False
    def setUp(self):
        name = 'test_' + uuid.uuid4().hex
        with psycopg.connect(self.admin_url, autocommit=True) as conn:
            conn.execute('CREATE DATABASE ' + name)
        self.config = D.postgres_config(self.admin_url.rsplit('/', 1)[0] + '/' + name)
        self.repo = SQLRepository(self.config)
        self.repo.migrate()

    def tearDown(self):
        pass  # The entire cluster is discarded on exit.

    def rows(self, sql, args=()):
        return tuple(super().rows(sql, args))


class PostgresPipeline(IsolatedPostgres, MySQLTests):
    def test_migration_preserves_populated_legacy_tables(self):
        self.test_reinitializing_schema_does_not_erase_data()
        D.migrate(self.config)
        self.assertEqual(len(self.rows('SELECT * FROM events')), 1)

    @unittest.skip('MySQL Workbench examples only')
    def test_workbench_queries_match_active_event_totals_and_percentages(self):
        pass


class PostgresRemote(IsolatedPostgres, RemoteMySQLTests):
    def setUp(self):
        super().setUp()
        roster, self.payload = upload()
        self.repo.apply_roster_csv(csv_text(
            ('player_id','player_name','jersey_number','enrollment_year','status_override'), roster))


def run(callback):
    bindir = Path(os.environ['PG_BIN']).resolve()
    with tempfile.TemporaryDirectory(prefix='courtside-pg-') as tmp:
        data = Path(tmp) / 'data'
        password = secrets.token_hex(24)
        pwfile = Path(tmp) / 'pw'
        pwfile.write_text(password)
        subprocess.run([bindir/'initdb', '-D', data, '-U', 'postgres', '-E', 'UTF8',
                        '--locale=C', '--auth=scram-sha-256', '--pwfile', pwfile], check=True)
        pwfile.unlink()
        with socket.socket() as sock:
            sock.bind(('127.0.0.1', 0))
            port = sock.getsockname()[1]
        ctl = [bindir/'pg_ctl', '-D', data, '-w']
        subprocess.run(ctl + ['-l', Path(tmp)/'log', '-o', f'-h 127.0.0.1 -p {port}', 'start'], check=True)
        try:
            return callback(f'postgresql://postgres:{password}@127.0.0.1:{port}/postgres')
        finally:
            subprocess.run(ctl + ['-m', 'fast', 'stop'], check=True)


def suite(url):
    IsolatedPostgres.admin_url = url
    tests = unittest.TestSuite(unittest.defaultTestLoader.loadTestsFromTestCase(cls)
                               for cls in (PostgresPipeline, PostgresRemote))
    return unittest.TextTestRunner(verbosity=2).run(tests).wasSuccessful()


if __name__ == '__main__':
    raise SystemExit(0 if run(suite) else 1)
