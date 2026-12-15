import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "homework.db"
SCHEMA_PATH = BASE_DIR / "schema.sql"


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_db() -> None:
    schema = SCHEMA_PATH.read_text(encoding="utf-8")
    with get_connection() as conn:
        conn.executescript(schema)


def list_tasks() -> list[dict]:
    with get_connection() as conn:
        rows = conn.execute(
            "SELECT id, subject, description, due_date, completed, created_at "
            "FROM tasks ORDER BY completed ASC, id DESC"
        ).fetchall()
    return [dict(row) for row in rows]


def add_task(subject: str, description: str, due_date: str | None) -> dict:
    with get_connection() as conn:
        cursor = conn.execute(
            "INSERT INTO tasks (subject, description, due_date) VALUES (?, ?, ?)",
            (subject.strip(), description.strip(), due_date.strip() if due_date else None),
        )
        task_id = cursor.lastrowid
        row = conn.execute(
            "SELECT id, subject, description, due_date, completed, created_at FROM tasks WHERE id = ?",
            (task_id,),
        ).fetchone()
    return dict(row)


def toggle_task(task_id: int) -> dict | None:
    with get_connection() as conn:
        conn.execute(
            "UPDATE tasks SET completed = CASE WHEN completed = 0 THEN 1 ELSE 0 END WHERE id = ?",
            (task_id,),
        )
        row = conn.execute(
            "SELECT id, subject, description, due_date, completed, created_at FROM tasks WHERE id = ?",
            (task_id,),
        ).fetchone()
    return dict(row) if row else None


def delete_task(task_id: int) -> bool:
    with get_connection() as conn:
        cursor = conn.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        return cursor.rowcount > 0
