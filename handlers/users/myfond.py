import asyncpg
from aiogram import types
from aiogram.dispatcher.filters.builtin import CommandStart
from aiogram.types import ReplyKeyboardRemove
from aiogram.dispatcher import FSMContext
from loader import dp, db, bot
from data.config import ADMINS
import asyncio
import asyncpg

@dp.message_handler(text="Mening to‘lovlarim")
async def show_my_donates(message: types.Message):
    user = await db.select_user(telegram_id=message.from_user.id)
    if not user:
        return await message.answer("❌ Siz hali donat qilmagansiz.")

    donates = await db.select_user_donates(user_id=user["id"])
    if not donates:
        return await message.answer("❌ Sizda hali donat yo‘q.")

    text = "🧾 Sizning donatlaringiz:\n\n"
    for d in donates:
        text += f"💵 {d['amount']} ₩ | 📅 {d['date'].strftime('%Y-%m-%d %H:%M')}\n"

    await message.answer(text)