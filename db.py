import aiosqlite

DB_NAME = "reminders.db"

async def init_db():
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS reminders (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER,
                text TEXT,
                remind_time TEXT
            )
        """)
        await db.commit()

async def add_reminder(user_id, text, remind_time):
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute(
            "INSERT INTO reminders (user_id, text, remind_time) VALUES (?, ?, ?)",
            (user_id, text, remind_time)
        )
        await db.commit()

async def get_due_reminders(current_time):
    async with aiosqlite.connect(DB_NAME) as db:
        cursor = await db.execute(
            "SELECT id, user_id, text FROM reminders WHERE remind_time <= ?",
            (current_time,)
        )
        rows = await cursor.fetchall()
        return rows

async def delete_reminder(reminder_id):
    async with aiosqlite.connect(DB_NAME) as db:
        await db.execute("DELETE FROM reminders WHERE id = ?", (reminder_id,))
        await db.commit()