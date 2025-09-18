import asyncpg
from aiogram import types
from aiogram.dispatcher.filters.builtin import CommandStart
from aiogram.types import ReplyKeyboardRemove
from aiogram.dispatcher import FSMContext
from loader import dp, db, bot
from data.config import ADMINS
import asyncio
import asyncpg

@dp.message_handler(text="Fond statistikasi")
async def donate_sum(message: types.Message):
    sum = await db.sum_all_donates()
    await message.answer(f"Fondimizda {sum} won pul bor! ")



