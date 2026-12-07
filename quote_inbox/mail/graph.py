from quote_inbox.message import Message
from datetime import datetime

GRAPH_MESSAGE = {
    "id": "AAMkAD-fake-001",
    "internetMessageId": "<fake-001@example.test>",
    "subject": "RFQ 2341-778 OH x1",
    "conversationId": "AAQkAD-conv-001",
    "body": {"contentType": "text", "content": "Please quote 2341-778, OH, qty 1."},
    "bodyPreview": "Please quote 2341-778, OH, qty 1.",
    "from": {"emailAddress": {"name": "Example Buyer", "address": "buyer@example.test"}},
    "hasAttachments": False,
    "receivedDateTime": "2026-12-01T14:03:22Z",
}

def message_from_graph(data: dict) -> Message:
    dt = datetime.fromisoformat(data["receivedDateTime"])
    return Message(
        id = data["id"],
        internet_message_id = data["internetMessageId"],
        subject = data["subject"],
        conversation_id = data["conversationId"],
        body_content = data["body"]["content"],
        body_content_type = data["body"]["contentType"],
        body_preview = data["bodyPreview"],
        sender_address = data["from"]["emailAddress"]["address"] | None,
        sender_name = data["from"]["emailAddress"]["name"] | None,
        has_attachments = data["hasAttachments"],
        received_date_time = dt
    )

print(message_from_graph(GRAPH_MESSAGE))