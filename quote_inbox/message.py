from dataclasses import dataclass
from datetime import datetime


@dataclass(frozen=True)
class Message:
    id: str
    internet_message_id: str
    subject: str | None
    conversation_id: str
    body_content: str | None
    body_content_type: str | None
    body_preview: str | None
    sender_address: str | None
    sender_name: str | None
    has_attachments: bool
    received_date_time: datetime