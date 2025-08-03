import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.enums import ParseMode
from aiogram.types import Message
from aiogram.filters import Command
from datetime import datetime
from db import init_db, add_reminder
from scheduler import start_scheduler

TOKEN = "ВАШ_ТОКЕН_ЗДЕСЬ"
bot = Bot(token=TOKEN, parse_mode=ParseMode.HTML)
dp = Dispatcher()

@dp.message(Command("start"))
async def start(msg: Message):
    await msg.answer("Привет! Отправь мне напоминание в формате:\n\n<текст> | <время в формате ГГГГ-ММ-ДД ЧЧ:ММ>")

@dp.message()
async def handle_reminder(msg: Message):
    try:
        text, time_str = msg.text.split("|")
        text = text.strip()
        remind_time = datetime.strptime(time_str.strip(), "%Y-%m-%d %H:%M")
        await add_reminder(msg.from_user.id, text, remind_time.strftime("%Y-%m-%d %H:%M"))
        await msg.answer("✅ Напоминание добавлено!")
    except Exception:
        await msg.answer("⚠️ Неверный формат. Пример:\nПозвонить маме | 2025-08-04 19:30")

async def main():
    await init_db()
    start_scheduler(bot)
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())