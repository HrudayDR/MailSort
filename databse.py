
import sqlite3
import os

DB_PATH = os.getenv("DB_PATH", "emails.db")


def create_database():
    os.makedirs(os.path.dirname(DB_PATH) or ".", exist_ok=True)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS emails (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            sender TEXT NOT NULL,
            subject TEXT NOT NULL,
            body TEXT NOT NULL,
            category TEXT NOT NULL,
            priority TEXT NOT NULL
        )
    """)

    cursor.execute("PRAGMA table_info(emails)")
    columns = [column[1] for column in cursor.fetchall()]

    if "gmail_message_id" not in columns:
        cursor.execute("""
            ALTER TABLE emails
            ADD COLUMN gmail_message_id TEXT
        """)

    cursor.execute("""
        CREATE UNIQUE INDEX IF NOT EXISTS
        unique_gmail_message
        ON emails(gmail_message_id)
    """)

    conn.commit()
    conn.close()


def add_email(sender, subject, body, category, priority,
              gmail_message_id=None):

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT OR IGNORE INTO emails
        (sender, subject, body, category, priority, gmail_message_id)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (
        sender,
        subject,
        body,
        category,
        priority,
        gmail_message_id
    ))

    inserted = cursor.rowcount == 1

    conn.commit()
    conn.close()

    return inserted


def get_emails():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM emails ORDER BY id DESC")

    emails = cursor.fetchall()

    conn.close()
    return emails
