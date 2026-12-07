import unittest
from datetime import UTC, datetime

from quote_inbox.mail.graph import message_from_graph
from quote_inbox.message import Message

# A fictional message in the shape Microsoft Graph returns. Do not add real mail here.
GRAPH_MESSAGE = {
    "id": "AAMkAD-fake-001",
    "internetMessageId": "<fake-001@example.test>",
    "subject": "RFQ 2341-778 OH x1",
    "conversationId": "AAQkAD-conv-001",
    "body": {"contentType": "text", "content": "Please quote 2341-778, OH, qty 1."},
    "bodyPreview": "Please quote 2341-778, OH, qty 1.",
    "from": {
        "emailAddress": {"name": "Example Buyer", "address": "buyer@example.test"}
    },
    "hasAttachments": False,
    "receivedDateTime": "2026-12-01T14:03:22Z",
}

EXPECTED = Message(
    id="AAMkAD-fake-001",
    internet_message_id="<fake-001@example.test>",
    subject="RFQ 2341-778 OH x1",
    conversation_id="AAQkAD-conv-001",
    body_content="Please quote 2341-778, OH, qty 1.",
    body_content_type="text",
    body_preview="Please quote 2341-778, OH, qty 1.",
    sender_address="buyer@example.test",
    sender_name="Example Buyer",
    has_attachments=False,
    received_date_time=datetime(2026, 12, 1, 14, 3, 22, tzinfo=UTC),
)


class TestMessageFromGraph(unittest.TestCase):
    def test_full_message(self):
        self.assertEqual(message_from_graph(GRAPH_MESSAGE), EXPECTED)

    def test_received_time_keeps_utc(self):
        result = message_from_graph(GRAPH_MESSAGE)
        self.assertEqual(result.received_date_time.utcoffset().total_seconds(), 0)

    def test_no_from_key_gives_no_sender(self):
        data = {k: v for k, v in GRAPH_MESSAGE.items() if k != "from"}
        result = message_from_graph(data)
        self.assertIsNone(result.sender_address)
        self.assertIsNone(result.sender_name)

    def test_from_null_gives_no_sender(self):
        result = message_from_graph({**GRAPH_MESSAGE, "from": None})
        self.assertIsNone(result.sender_address)
        self.assertIsNone(result.sender_name)

    def test_missing_required_field_raises(self):
        data = {k: v for k, v in GRAPH_MESSAGE.items() if k != "id"}
        with self.assertRaises(KeyError):
            message_from_graph(data)

    def test_input_is_not_changed(self):
        before = dict(GRAPH_MESSAGE)
        message_from_graph(GRAPH_MESSAGE)
        self.assertEqual(GRAPH_MESSAGE, before)
