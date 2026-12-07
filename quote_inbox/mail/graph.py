from datetime import datetime

from quote_inbox.message import Message


def message_from_graph(data: dict) -> Message:
    """Turn one message from Microsoft Graph's JSON into a Message.

    Fields every message must have use data[...], so a missing one raises KeyError
    instead of being invented. Optional fields use .get(), so a missing one is None.
    A message without a sender (a draft, for example) gets None for both sender fields.
    """
    sender = (data.get("from") or {}).get("emailAddress") or {}
    body = data.get("body") or {}
    return Message(
        id=data["id"],
        internet_message_id=data["internetMessageId"],
        subject=data.get("subject"),
        conversation_id=data["conversationId"],
        body_content=body.get("content"),
        body_content_type=body.get("contentType"),
        body_preview=data.get("bodyPreview"),
        sender_address=sender.get("address"),
        sender_name=sender.get("name"),
        has_attachments=data["hasAttachments"],
        received_date_time=datetime.fromisoformat(data["receivedDateTime"]),
    )
