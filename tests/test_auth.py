import stat
import tempfile
import unittest
from pathlib import Path

import msal

from quote_inbox.mail.auth import load_cache, save_cache


class TestTokenCacheFile(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name) / "var" / "token_cache.json"

    def tearDown(self):
        self.tmp.cleanup()

    def test_first_run_without_file_gives_empty_cache(self):
        cache = load_cache(self.path)
        self.assertIsInstance(cache, msal.SerializableTokenCache)
        self.assertFalse(self.path.exists())

    def test_unchanged_cache_is_not_written(self):
        save_cache(msal.SerializableTokenCache(), self.path)
        self.assertFalse(self.path.exists())

    def test_changed_cache_is_written_private_and_reloads(self):
        cache = msal.SerializableTokenCache()
        cache.has_state_changed = True
        save_cache(cache, self.path)

        self.assertTrue(self.path.exists())
        self.assertEqual(stat.S_IMODE(self.path.stat().st_mode), 0o600)
        self.assertEqual(load_cache(self.path).serialize(), cache.serialize())

    def test_existing_loose_file_is_made_private(self):
        self.path.parent.mkdir(parents=True)
        self.path.write_text("{}")
        self.path.chmod(0o644)

        cache = msal.SerializableTokenCache()
        cache.has_state_changed = True
        save_cache(cache, self.path)

        self.assertEqual(stat.S_IMODE(self.path.stat().st_mode), 0o600)
