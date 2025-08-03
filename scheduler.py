from apscheduler.schedulers.asyncio import AsyncIOScheduler
from db import get_due_reminders, delete_reminder
from datetime import datetime
from aiogram import Bot

scheduler = AsyncIOScheduler()

def start_scheduler(bot: Bot):
    async def check_reminders():
        now = datetime.now().strftime("%Y-%m-%d %H:%M")
        reminders = await get_due_reminders(now)
        for reminder in reminders:
            reminder_id, user_id, text = reminder
            try:
                await bot.send_message(user_id, f"🔔 Напоминание: {text}")
                await delete_reminder(reminder_id)
            except:
                pass

    scheduler.add_job(check_reminders, "interval", minutes=1)
    scheduler.start()