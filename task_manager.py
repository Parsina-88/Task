from database import connect_db
from datetime import datetime


# CREATE: Add a new task
def add_task(title, description="", due_date=""):
    conn = connect_db()
    cursor = conn.cursor()

    created_at = datetime.now().isoformat(timespec="seconds")

    cursor.execute("""
        INSERT INTO tasks (title, description, due_date, created_at)
        VALUES (?, ?, ?, ?)
    """, (title, description, due_date, created_at))

    conn.commit()
    conn.close()


# READ: Get all tasks
def get_tasks():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks ORDER BY id DESC")
    tasks = cursor.fetchall()

    conn.close()
    return tasks


# UPDATE: Edit an existing task
def update_task(task_id, title, description, due_date):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE tasks
        SET title = ?, description = ?, due_date = ?
        WHERE id = ?
    """, (title, description, due_date, task_id))

    conn.commit()
    conn.close()


# DELETE: Delete a task
def delete_task(task_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM tasks WHERE id = ?",
        (task_id,)
    )

    conn.commit()
    conn.close()


# COMPLETE: Mark a task as completed
def complete_task(task_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE tasks
        SET completed = 1
        WHERE id = ?
    """, (task_id,))

    conn.commit()
    conn.close()


# UNCOMPLETE: Mark a task as incomplete
def uncomplete_task(task_id):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE tasks
        SET completed = 0
        WHERE id = ?
    """, (task_id,))

    conn.commit()
    conn.close()


# GET COMPLETED TASKS
def get_completed_tasks():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM tasks WHERE completed = 1"
    )

    tasks = cursor.fetchall()
    conn.close()

    return tasks


# GET PENDING TASKS
def get_pending_tasks():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM tasks WHERE completed = 0"
    )

    tasks = cursor.fetchall()
    conn.close()

    return tasks


# GET TOTAL TASK COUNT
def get_task_count():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM tasks")
    count = cursor.fetchone()[0]

    conn.close()
    return count