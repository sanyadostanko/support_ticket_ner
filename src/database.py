
import sqlite3
from pathlib import Path
from datetime import datetime

# Путь к базе данных
BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "support.db"


# Подключение к базе данных
def get_connection():
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


# Создание таблицы обращений
def init_db():
    with get_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS tickets (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                text TEXT NOT NULL,
                products TEXT NOT NULL,
                versions TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Новое',
                created_at TEXT NOT NULL
            )
        """)

        connection.execute("""
            CREATE TABLE IF NOT EXISTS ticket_status_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ticket_id INTEGER NOT NULL,
                status TEXT NOT NULL,
                changed_at TEXT NOT NULL,
                FOREIGN KEY (ticket_id) REFERENCES tickets(id)
            )
        """)


# Сохранение нового обращения
# Сохранение нового обращения
def create_ticket(text, products, versions):
    created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with get_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO tickets (text, products, versions, created_at)
            VALUES (?, ?, ?, ?)
            """,
            (
                text,
                ", ".join(products),
                ", ".join(versions),
                created_at
            )
        )

        ticket_id = cursor.lastrowid

        # Добавление первоначального статуса в историю
        connection.execute(
            """
            INSERT INTO ticket_status_history (ticket_id, status, changed_at)
            VALUES (?, ?, ?)
            """,
            (ticket_id, "Новое", created_at)
        )

        return ticket_id


# Получение всех обращений
def get_all_tickets():
    with get_connection() as connection:
        rows = connection.execute(
            "SELECT * FROM tickets ORDER BY id DESC"
        ).fetchall()

        return [dict(row) for row in rows]


# Получение одного обращения по номеру
def get_ticket_by_id(ticket_id):
    with get_connection() as connection:
        row = connection.execute(
            "SELECT * FROM tickets WHERE id = ?",
            (ticket_id,)
        ).fetchone()

        return dict(row) if row else None


# Получение истории изменения статусов обращения
def get_ticket_history(ticket_id):
    with get_connection() as connection:
        rows = connection.execute(
            """
            SELECT status, changed_at
            FROM ticket_status_history
            WHERE ticket_id = ?
            ORDER BY id ASC
            """,
            (ticket_id,)
        ).fetchall()

        return [dict(row) for row in rows]

# Изменение статуса обращения
# Изменение статуса обращения с сохранением истории
def update_ticket_status(ticket_id, status):
    changed_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with get_connection() as connection:
        # Получаем текущий статус обращения
        row = connection.execute(
            "SELECT status FROM tickets WHERE id = ?",
            (ticket_id,)
        ).fetchone()

        # Если обращение не найдено
        if row is None:
            return False

        # Если статус не изменился, новую запись не добавляем
        if row["status"] == status:
            return True

        # Обновляем статус обращения
        connection.execute(
            "UPDATE tickets SET status = ? WHERE id = ?",
            (status, ticket_id)
        )

        # Сохраняем новый статус в истории
        connection.execute(
            """
            INSERT INTO ticket_status_history (ticket_id, status, changed_at)
            VALUES (?, ?, ?)
            """,
            (ticket_id, status, changed_at)
        )

        return True

# Удаление обращения и его истории
def delete_ticket(ticket_id):
    with get_connection() as connection:
        # Сначала удаляем историю обращения
        connection.execute(
            "DELETE FROM ticket_status_history WHERE ticket_id = ?",
            (ticket_id,)
        )

        # Затем удаляем само обращение
        cursor = connection.execute(
            "DELETE FROM tickets WHERE id = ?",
            (ticket_id,)
        )

        return cursor.rowcount > 0