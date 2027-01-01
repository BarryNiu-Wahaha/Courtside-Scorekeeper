import os
import unittest
from unittest.mock import patch

from scorekeeper_pipeline import database
from scorekeeper_remote.repository import SQLRepository


class PostgresConfigTests(unittest.TestCase):
    def test_direct_url_takes_precedence_and_remote_tls_is_enforced(self):
        url = 'postgresql://owner:fakepw@ep-test.example/neondb?sslmode=disable'
        with patch.dict(os.environ, {'DATABASE_URL': url, 'MYSQL_HOST': 'unused'}):
            config = SQLRepository.from_env().config
        self.assertNotIn('fakepw', repr(config))
        self.assertEqual(config.database, 'neondb')
        with patch('psycopg.connect') as connect, patch('psycopg.types.json.set_json_loads'):
            database.connect(config)
        self.assertEqual(connect.call_args.kwargs['sslmode'], 'verify-full')
        self.assertEqual(connect.call_args.kwargs['sslrootcert'], 'system')

    def test_explicit_mysql_target_cannot_be_redirected(self):
        from scorekeeper_pipeline.__main__ import main
        with patch.dict(os.environ, {'DATABASE_URL': 'postgresql://localhost/other'}), \
             patch('scorekeeper_pipeline.database.connect') as connect, patch('sys.stderr'):
            self.assertEqual(main(['init-db', '--host=localhost']), 2)
            connect.assert_not_called()

    def test_neon_env_selects_direct_connection_for_publication(self):
        values = {'DATABASE_URL': 'postgresql://ep-test-pooler.example/neondb',
                  'DATABASE_URL_UNPOOLED': 'postgresql://ep-test.example/neondb'}
        with patch.dict(os.environ, values, clear=True):
            config = SQLRepository.from_env().config
        self.assertEqual(config.host, 'ep-test.example')

    def test_bad_urls_never_fall_back_to_mysql(self):
        for value in ('', 'mysql://example/db', 'postgresql://ep-x-pooler.example/db',
                      'postgresql://localhost/db?hostaddr=192.0.2.1'):
            with self.subTest(value=value), patch.dict(os.environ, {'DATABASE_URL': value}):
                with self.assertRaises(ValueError):
                    SQLRepository.from_env()
