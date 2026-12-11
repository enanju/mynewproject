import mysql.connector
from mysql.connector import Error


def get_connection():
    """Connect to the MySQL database."""
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="crud_demo",
    )


def init_db():
    """Create database and tables if they do not exist."""
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
    )
    cursor = conn.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS crud_demo")
    cursor.execute("USE crud_demo")
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS tasks (
            id INT AUTO_INCREMENT PRIMARY KEY,
            title VARCHAR(100) NOT NULL,
            status VARCHAR(20) DEFAULT 'pending'
        )
        """
    )
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS notes (
            id INT AUTO_INCREMENT PRIMARY KEY,
            subject VARCHAR(100) NOT NULL,
            body TEXT NOT NULL
        )
        """
    )
    conn.commit()
    cursor.close()
    conn.close()


# --- TASKS CRUD ---
def create_task(title: str, status: str = "pending") -> int:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO tasks (title, status) VALUES (%s, %s)",
        (title, status),
    )
    conn.commit()
    new_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return new_id


def read_tasks() -> list[tuple]:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, status FROM tasks ORDER BY id")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows


def update_task(task_id: int, title: str, status: str) -> int:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE tasks SET title = %s, status = %s WHERE id = %s",
        (title, status, task_id),
    )
    conn.commit()
    updated = cursor.rowcount
    cursor.close()
    conn.close()
    return updated


def delete_task(task_id: int) -> int:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tasks WHERE id = %s", (task_id,))
    conn.commit()
    deleted = cursor.rowcount
    cursor.close()
    conn.close()
    return deleted


# --- NOTES CRUD ---
def create_note(subject: str, body: str) -> int:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO notes (subject, body) VALUES (%s, %s)",
        (subject, body),
    )
    conn.commit()
    new_id = cursor.lastrowid
    cursor.close()
    conn.close()
    return new_id


def read_notes() -> list[tuple]:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, subject, body FROM notes ORDER BY id")
    rows = cursor.fetchall()
    cursor.close()
    conn.close()
    return rows


def update_note(note_id: int, subject: str, body: str) -> int:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE notes SET subject = %s, body = %s WHERE id = %s",
        (subject, body, note_id),
    )
    conn.commit()
    updated = cursor.rowcount
    cursor.close()
    conn.close()
    return updated


def delete_note(note_id: int) -> int:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM notes WHERE id = %s", (note_id,))
    conn.commit()
    deleted = cursor.rowcount
    cursor.close()
    conn.close()
    return deleted


if __name__ == "__main__":
    try:
        init_db()

        # Test Tasks
        task_id = create_task("Finish Python MySQL project")
        print("Created task ID:", task_id)
        print("All tasks:", read_tasks())
        update_task(task_id, "Finish Python MySQL project", "completed")
        print("After update:", read_tasks())
        delete_task(task_id)
        print("After delete:", read_tasks())

        # Test Notes
        note_id = create_note("Flask Tip", "Restart server after editing routes")
        print("Created note ID:", note_id)
        print("All notes:", read_notes())
        update_note(note_id, "Flask Tip", "Use debug=True for auto-reload")
        print("After note update:", read_notes())
        delete_note(note_id)
        print("After note delete:", read_notes())

    except Error as e:
        print("MySQL Error:", e)