from aiogram import types
from aiogram.dispatcher.filters.builtin import CommandStart
import logging
from keyboards.default.startMenu import menuStart
from loader import dp
from filters import IsGroup

@dp.message_handler(IsGroup(),CommandStart())
async def bot_start(message: types.Message):
    logging.info(message)
    await message.answer(f"Salom, {message.from_user.full_name}!\nSiz guruhdasz")
