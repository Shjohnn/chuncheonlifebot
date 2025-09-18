import asyncpg
from aiogram import types
from aiogram.dispatcher.filters.builtin import CommandStart
from keyboards.default.startMenu import menuStart
from aiogram.types import ReplyKeyboardRemove
from loader import dp, db, bot
from data.config import ADMINS


@dp.message_handler(CommandStart())
async def bot_start(message: types.Message):
    try:
        user = await db.add_user(
            telegram_id=message.from_user.id,
            full_name=message.from_user.full_name,
            username=message.from_user.username
        )
    except asyncpg.exceptions.UniqueViolationError:
        user = await db.select_user(telegram_id=message.from_user.id)

    await message.answer("Xush kelibsiz!",reply_markup=menuStart)

    # foydalanuvchi ma'lumotlari
    user_id = message.from_user.id
    full_name = message.from_user.full_name
    username = message.from_user.username

    # mention qilish
    if username:
        mention = f"@{username}"
    else:
        mention = f"<a href='tg://user?id={user_id}'>{full_name}</a>"

    # ADMINGA xabar beramiz
    count = await db.count_main_users()
    msg = f"{mention} bazaga qo'shildi.\nBazada {count} ta foydalanuvchi bor."

    await bot.send_message(chat_id=ADMINS[0], text=msg, parse_mode="HTML",reply_markup=ReplyKeyboardRemove())
