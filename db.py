import sqlite3
from typing import Optional
import config


def get_connection(db_path: str = config.DB_PATH) -> sqlite3.Connection:
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn


def init_db(db_path: str = config.DB_PATH) -> None:
    with get_connection(db_path) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS repair_orders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                description TEXT NOT NULL,
                category TEXT NOT NULL,
                urgency TEXT NOT NULL,
                building TEXT NOT NULL,
                status TEXT NOT NULL
            )
            """
        )
        conn.commit()


def insert_repair(
    description: str,
    category: str,
    urgency: str,
    building: str,
    status: str,
    db_path: str = config.DB_PATH,
) -> int:
    with get_connection(db_path) as conn:
        cursor = conn.execute(
            """
            INSERT INTO repair_orders (description, category, urgency, building, status)
            VALUES (?, ?, ?, ?, ?)
            """,
            (description, category, urgency, building, status),
        )
        conn.commit()
        return int(cursor.lastrowid)


def fetch_repairs(category: Optional[str] = None, db_path: str = config.DB_PATH) -> list[dict]:
    with get_connection(db_path) as conn:
        if category and category != "全部":
            rows = conn.execute(
                """
                SELECT id, description, category, urgency, building, status
                FROM repair_orders
                WHERE category = ?
                """,
                (category,),
            ).fetchall()
        else:
            rows = conn.execute(
                """
                SELECT id, description, category, urgency, building, status
                FROM repair_orders
                """
            ).fetchall()
    return [dict(row) for row in rows]


def fetch_repair_by_id(repair_id: int, db_path: str = config.DB_PATH) -> Optional[dict]:
    with get_connection(db_path) as conn:
        row = conn.execute(
            """
            SELECT id, description, category, urgency, building, status
            FROM repair_orders
            WHERE id = ?
            """,
            (repair_id,),
        ).fetchone()
    return dict(row) if row else None


def update_repair_status(repair_id: int, status: str, db_path: str = config.DB_PATH) -> None:
    with get_connection(db_path) as conn:
        conn.execute(
            """
            UPDATE repair_orders
            SET status = ?
            WHERE id = ?
            """,
            (status, repair_id),
        )
        conn.commit()