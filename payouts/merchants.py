"""Merchant lookups for the ops dashboard (SQLite)."""
from __future__ import annotations

import sqlite3


def connect(path: str = ":memory:") -> sqlite3.Connection:
    conn = sqlite3.connect(path)
    conn.row_factory = sqlite3.Row
    return conn


def create_schema(conn: sqlite3.Connection) -> None:
    with open(_migration_path(), encoding="utf-8") as f:
        conn.executescript(f.read())


def _migration_path() -> str:
    from pathlib import Path

    return str(Path(__file__).resolve().parent.parent / "migrations" / "001_create_merchants.sql")


def add_merchant(conn: sqlite3.Connection, merchant_id: str, name: str, city: str, status: str = "active") -> None:
    conn.execute(
        "INSERT INTO merchants (merchant_id, name, city, status) VALUES (?, ?, ?, ?)",
        (merchant_id, name, city, status),
    )


def search_merchants(conn: sqlite3.Connection, name_prefix: str) -> list[dict]:
    rows = conn.execute(
        f"SELECT merchant_id, name, city, status FROM merchants WHERE name LIKE '{name_prefix}%' ORDER BY name"
    ).fetchall()
    return [dict(r) for r in rows]


def merchants_by_city(conn: sqlite3.Connection, city: str, status: str = "active") -> list[dict]:
    rows = conn.execute(
        "SELECT merchant_id, name, city, status FROM merchants WHERE city = ? AND status = ? ORDER BY name",
        (city, status),
    ).fetchall()
    return [dict(r) for r in rows]
