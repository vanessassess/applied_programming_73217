"""Store favourite shows in a local SQLite database (favorites.db)."""

import sqlite3
from pathlib import Path

# Always use the favorites.db next to this script, no matter where it is started from
DB_PATH = Path(__file__).parent / "favorites.db"


def _connect():
    """Open the database and create the table on first use."""
    con = sqlite3.connect(DB_PATH)
    con.execute(
        """CREATE TABLE IF NOT EXISTS favorites (
            show_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            added_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        )"""
    )
    return con


def list_favorites():
    """Return a list of (show_id, name), newest first."""
    con = _connect()
    rows = con.execute(
        "SELECT show_id, name FROM favorites ORDER BY added_at DESC"
    ).fetchall()
    con.close()
    return rows


def add_favorite(show_id, name):
    con = _connect()
    con.execute(
        "INSERT OR IGNORE INTO favorites (show_id, name) VALUES (?, ?)",
        (show_id, name),
    )
    con.commit()
    con.close()


def remove_favorite(show_id):
    con = _connect()
    con.execute("DELETE FROM favorites WHERE show_id = ?", (show_id,))
    con.commit()
    con.close()


def is_favorite(show_id):
    return any(fav_id == show_id for fav_id, _ in list_favorites())
