import sqlite3
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path


DEFAULT_USERS = [
    ("u1", "Aisha Khan"),
    ("u2", "Daniel Lee"),
    ("u3", "Priya Nair"),
    ("u4", "Marcus Chen"),
    ("admin", "Portal Admin"),
]


class KudosService:
    def __init__(self, db_path):
        self.db_path = Path(db_path)

    def connect(self):
        connection = sqlite3.connect(self.db_path)
        connection.row_factory = sqlite3.Row
        return connection

    @contextmanager
    def session(self):
        connection = self.connect()
        try:
            yield connection
            connection.commit()
        finally:
            connection.close()

    def initialize(self):
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        with self.session() as connection:
            connection.executescript(
                """
                CREATE TABLE IF NOT EXISTS users (
                    id TEXT PRIMARY KEY,
                    name TEXT NOT NULL
                );

                CREATE TABLE IF NOT EXISTS kudos (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    sender_id TEXT NOT NULL,
                    recipient_id TEXT NOT NULL,
                    message TEXT NOT NULL,
                    created_at TEXT NOT NULL,
                    is_visible INTEGER NOT NULL DEFAULT 1,
                    FOREIGN KEY (sender_id) REFERENCES users(id),
                    FOREIGN KEY (recipient_id) REFERENCES users(id)
                );
                """
            )

            existing = connection.execute("SELECT COUNT(*) AS count FROM users").fetchone()
            if existing["count"] == 0:
                connection.executemany(
                    "INSERT INTO users (id, name) VALUES (?, ?)",
                    DEFAULT_USERS,
                )

    def list_users(self):
        with self.session() as connection:
            rows = connection.execute(
                "SELECT id, name FROM users ORDER BY name"
            ).fetchall()
        return [dict(row) for row in rows]

    def create_kudos(self, sender_id, recipient_id, message):
        normalized = message.strip()
        if not normalized:
            raise ValueError("Message is required.")
        if len(normalized) > 280:
            raise ValueError("Message must be 280 characters or fewer.")
        if sender_id == recipient_id:
            raise ValueError("Users cannot send kudos to themselves.")

        with self.session() as connection:
            known_users = {
                row["id"]
                for row in connection.execute("SELECT id FROM users").fetchall()
            }
            if sender_id not in known_users or recipient_id not in known_users:
                raise ValueError("Selected user does not exist.")

            created_at = datetime.now(timezone.utc).isoformat()
            connection.execute(
                """
                INSERT INTO kudos (sender_id, recipient_id, message, created_at, is_visible)
                VALUES (?, ?, ?, ?, 1)
                """,
                (sender_id, recipient_id, normalized, created_at),
            )

    def list_visible_kudos(self):
        with self.session() as connection:
            rows = connection.execute(
                """
                SELECT
                    k.id,
                    sender.name AS sender_name,
                    recipient.name AS recipient_name,
                    k.message,
                    k.created_at
                FROM kudos k
                JOIN users sender ON sender.id = k.sender_id
                JOIN users recipient ON recipient.id = k.recipient_id
                WHERE k.is_visible = 1
                ORDER BY k.created_at DESC
                """
            ).fetchall()
        return [dict(row) for row in rows]

    def list_all_kudos(self):
        with self.session() as connection:
            rows = connection.execute(
                """
                SELECT
                    k.id,
                    sender.name AS sender_name,
                    recipient.name AS recipient_name,
                    k.message,
                    k.created_at,
                    k.is_visible
                FROM kudos k
                JOIN users sender ON sender.id = k.sender_id
                JOIN users recipient ON recipient.id = k.recipient_id
                ORDER BY k.created_at DESC
                """
            ).fetchall()
        return [dict(row) for row in rows]

    def hide_kudos(self, kudos_id):
        with self.session() as connection:
            connection.execute(
                "UPDATE kudos SET is_visible = 0 WHERE id = ?",
                (kudos_id,),
            )

    def delete_kudos(self, kudos_id):
        with self.session() as connection:
            connection.execute("DELETE FROM kudos WHERE id = ?", (kudos_id,))
