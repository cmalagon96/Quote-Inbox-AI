from typing import Protocol

from quote_inbox.message import Message


class MailClient(Protocol):
    def list_messages(self) -> list[Message]:
        ...