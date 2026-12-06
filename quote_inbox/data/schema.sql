CREATE TABLE IF NOT EXISTS messages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    graph_id TEXT NOT NULL,
    internet_message_id TEXT NOT NULL,
    subject TEXT,
    conversation_id TEXT NOT NULL,
    body_content TEXT,
    body_content_type TEXT,
    body_preview TEXT,
    sender_address TEXT,
    sender_name TEXT,
    has_attachments BOOLEAN NOT NULL,
    received_date_time TEXT NOT NULL,
    UNIQUE(graph_id)
);