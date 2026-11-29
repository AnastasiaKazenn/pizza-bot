import sqlite3
from typing import Dict, Optional

class OrderRepository:
    def __init__(self, db_path: str) -> None:
        self.db_path = db_path

    def _get_connection(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def init_schema(self) -> None:
        with self._get_connection() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS orders (
                    user_id INTEGER PRIMARY KEY,
                    pizza TEXT,
                    size TEXT,
                    drink TEXT,
                    step TEXT
                )
            """)
            conn.commit()

    def get_step(self, user_id: int) -> Optional[str]:
        with self._get_connection() as conn:
            cursor = conn.execute("SELECT step FROM orders WHERE user_id = ?", (user_id,))
            row = cursor.fetchone()
            return row["step"] if row else None

    def set_step(self, user_id: int, step: str) -> None:
        with self._get_connection() as conn:
            conn.execute("""
                INSERT INTO orders (user_id, step) VALUES (?, ?)
                ON CONFLICT(user_id) DO UPDATE SET step=excluded.step
            """, (user_id, step))
            conn.commit()

    def update_order(self, user_id: int, pizza: str = None, size: str = None, drink: str = None, step: str = None) -> None:
        with self._get_connection() as conn:
            conn.execute("""
                INSERT INTO orders (user_id, pizza, size, drink, step)
                VALUES (?, ?, ?, ?, ?)
                ON CONFLICT(user_id) DO UPDATE SET
                    pizza=COALESCE(excluded.pizza, pizza),
                    size=COALESCE(excluded.size, size),
                    drink=COALESCE(excluded.drink, drink),
                    step=COALESCE(excluded.step, step)
            """, (user_id, pizza, size, drink, step))
            conn.commit()

    def get_order(self, user_id: int) -> Dict[str, Optional[str]]:
        with self._get_connection() as conn:
            cursor = conn.execute("SELECT pizza, size, drink FROM orders WHERE user_id = ?", (user_id,))
            row = cursor.fetchone()
            if row:
                return {"pizza": row["pizza"], "size": row["size"], "drink": row["drink"]}
            return {"pizza": None, "size": None, "drink": None}

    def clear_active_order(self, user_id: int) -> None:
        with self._get_connection() as conn:
            conn.execute("DELETE FROM orders WHERE user_id = ?", (user_id,))
            conn.commit()
