from quote_inbox.message import Message


class FakeMailClient:
    def __init__(self, messages: list[Message]) -> None:
        self._messages = list(messages)

    def list_messages(self) -> list[Message]:
        return list(self._messages)