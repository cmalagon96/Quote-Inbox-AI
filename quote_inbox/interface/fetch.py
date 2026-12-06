"""Fetch the mail folder and store its messages."""

import sqlite3
from dataclasses import dataclass

from quote_inbox.data.messages import save_message
from quote_inbox.mail.client import MailClient


@dataclass(frozen=True)
class FetchSummary:
    """How many messages one fetch stored, and how many were already stored."""

    saved: int
    skipped: int


def fetch_messages(client: MailClient, conn: sqlite3.Connection) -> FetchSummary:
    """List the client's folder and save every message. Safe to run again."""
    saved = 0
    skipped = 0
    for message in client.list_messages():
        if save_message(conn, message):
            saved += 1
        else:
            skipped += 1
    return FetchSummary(saved=saved, skipped=skipped)
