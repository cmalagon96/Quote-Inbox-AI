import sqlite3
import unittest

from quote_inbox.data.messages import create_db
from quote_inbox.interface.fetch import FetchSummary, fetch_messages
from quote_inbox.mail.fake import FakeMailClient
from tests.sample_messages import ALL_MESSAGES, SUPPLIER_QUOTE


class TestFetchMessages(unittest.TestCase):
    def setUp(self):
        self.conn = sqlite3.connect(":memory:")
        self.addCleanup(self.conn.close)
        create_db(self.conn)

    def row_count(self):
        return self.conn.execute("SELECT COUNT(*) FROM messages").fetchone()[0]

    def test_saves_every_message_in_the_folder(self):
        summary = fetch_messages(FakeMailClient(ALL_MESSAGES), self.conn)
        self.assertEqual(summary, FetchSummary(saved=len(ALL_MESSAGES), skipped=0))
        self.assertEqual(self.row_count(), len(ALL_MESSAGES))

    def test_second_run_skips_everything(self):
        client = FakeMailClient(ALL_MESSAGES)
        fetch_messages(client, self.conn)
        summary = fetch_messages(client, self.conn)
        self.assertEqual(summary, FetchSummary(saved=0, skipped=len(ALL_MESSAGES)))
        self.assertEqual(self.row_count(), len(ALL_MESSAGES))

    def test_only_new_messages_are_saved(self):
        fetch_messages(FakeMailClient([SUPPLIER_QUOTE]), self.conn)
        summary = fetch_messages(FakeMailClient(ALL_MESSAGES), self.conn)
        self.assertEqual(
            summary, FetchSummary(saved=len(ALL_MESSAGES) - 1, skipped=1)
        )

    def test_empty_folder_saves_nothing(self):
        summary = fetch_messages(FakeMailClient([]), self.conn)
        self.assertEqual(summary, FetchSummary(saved=0, skipped=0))
        self.assertEqual(self.row_count(), 0)
