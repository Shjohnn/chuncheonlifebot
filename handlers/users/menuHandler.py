import logging
from keyboards.inline.products import categoryMenu
from loader import dp
from aiogram.types import Message
from aiogram.types import ReplyKeyboardRemove
from keyboards.default.startMenu import menuStart
from aiogram import types
from keyboards.default.addfond import addfond


@dp.message_handler(text="Guruh fondi")
async def show_fond_menu(message: types.Message):
    await message.answer("📊 Guruh fondi bo‘limi", reply_markup=addfond)


@dp.message_handler(text_contains="Q&A")
async def select_category(message: Message):
    logging.info(message)
    await message.answer("Bot haqida sizni qiziqtirgan savollar bolsa @Shukurjonematov ga murojat qiling !!!", reply_markup=menuStart)



@dp.message_handler(text="Orqaga")
async def back_to_main_menu(message: types.Message):
    await message.answer("🔙 Asosiy menyuga qaytdingiz", reply_markup=menuStart)