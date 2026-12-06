import sqlite3
from pathlib import Path

from quote_inbox.message import Message

table_schema = (Path(__file__).resolve().parent / "schema.sql").read_text()

def create_db(conn):
    cur = conn.cursor()
    cur.executescript(table_schema)

def save_message(conn: sqlite3.Connection, message: Message) -> bool:
    """Store one message. Return True if it was saved, False if it was already there."""
    sql_insert = """
        INSERT INTO messages (
            graph_id, internet_message_id, subject, conversation_id,
            body_content, body_content_type, body_preview,
            sender_address, sender_name, has_attachments, received_date_time
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ON CONFLICT (graph_id) DO NOTHING
    """
    values = (
        message.id,
        message.internet_message_id,
        message.subject,
        message.conversation_id,
        message.body_content,
        message.body_content_type,
        message.body_preview,
        message.sender_address,
        message.sender_name,
        message.has_attachments,
        message.received_date_time.isoformat(),
    )
    cursor = conn.execute(sql_insert, values)
    conn.commit()
    return cursor.rowcount == 1
