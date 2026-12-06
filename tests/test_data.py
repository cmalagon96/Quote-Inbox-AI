import sqlite3
import unittest

from quote_inbox.data.messages import create_db, save_message
from tests.sample_messages import (
    ALL_MESSAGES,
    NO_SENDER_NO_BODY,
    QUOTE_WITH_ATTACHMENT,
    SUPPLIER_QUOTE,
)


class TestCreateDb(unittest.TestCase):
    def setUp(self):
        self.conn = sqlite3.connect(":memory:")
        self.addCleanup(self.conn.close)

    def table_names(self):
        rows = self.conn.execute("SELECT name FROM sqlite_master WHERE type='table'")
        return [row[0] for row in rows]

    def test_creates_messages_table(self):
        create_db(self.conn)
        self.assertIn("messages", self.table_names())

    def test_running_twice_is_harmless(self):
        create_db(self.conn)
        create_db(self.conn)
        self.assertEqual(self.table_names().count("messages"), 1)


class TestSaveMessage(unittest.TestCase):
    def setUp(self):
        self.conn = sqlite3.connect(":memory:")
        self.addCleanup(self.conn.close)
        self.conn.row_factory = sqlite3.Row
        create_db(self.conn)

    def row_count(self):
        return self.conn.execute("SELECT COUNT(*) FROM messages").fetchone()[0]

    def stored(self, message):
        return self.conn.execute(
            "SELECT * FROM messages WHERE graph_id = ?", (message.id,)
        ).fetchone()

    def test_new_message_returns_true(self):
        self.assertTrue(save_message(self.conn, SUPPLIER_QUOTE))
        self.assertEqual(self.row_count(), 1)

    def test_same_message_twice_returns_false_and_keeps_one_row(self):
        save_message(self.conn, SUPPLIER_QUOTE)
        self.assertFalse(save_message(self.conn, SUPPLIER_QUOTE))
        self.assertEqual(self.row_count(), 1)

    def test_every_sample_message_can_be_saved(self):
        for message in ALL_MESSAGES:
            self.assertTrue(save_message(self.conn, message))
        self.assertEqual(self.row_count(), len(ALL_MESSAGES))

    def test_stored_values_match_the_message(self):
        save_message(self.conn, SUPPLIER_QUOTE)
        row = self.stored(SUPPLIER_QUOTE)
        self.assertEqual(row["graph_id"], SUPPLIER_QUOTE.id)
        self.assertEqual(row["internet_message_id"], SUPPLIER_QUOTE.internet_message_id)
        self.assertEqual(row["subject"], SUPPLIER_QUOTE.subject)
        self.assertEqual(row["conversation_id"], SUPPLIER_QUOTE.conversation_id)
        self.assertEqual(row["body_content"], SUPPLIER_QUOTE.body_content)
        self.assertEqual(row["body_content_type"], SUPPLIER_QUOTE.body_content_type)
        self.assertEqual(row["body_preview"], SUPPLIER_QUOTE.body_preview)
        self.assertEqual(row["sender_address"], SUPPLIER_QUOTE.sender_address)
        self.assertEqual(row["sender_name"], SUPPLIER_QUOTE.sender_name)
        self.assertEqual(row["has_attachments"], 0)
        self.assertEqual(row["received_date_time"], "2026-11-03T09:15:00+00:00")

    def test_missing_fields_are_stored_as_null(self):
        save_message(self.conn, NO_SENDER_NO_BODY)
        row = self.stored(NO_SENDER_NO_BODY)
        for column in (
            "body_content",
            "body_content_type",
            "body_preview",
            "sender_address",
            "sender_name",
        ):
            self.assertIsNone(row[column], column)

    def test_attachment_flag_is_stored(self):
        save_message(self.conn, QUOTE_WITH_ATTACHMENT)
        self.assertEqual(self.stored(QUOTE_WITH_ATTACHMENT)["has_attachments"], 1)
