import asyncpg
from aiogram import types
from aiogram.dispatcher.filters.builtin import CommandStart
from aiogram.types import ReplyKeyboardRemove
from aiogram.dispatcher import FSMContext
from loader import dp, db, bot
from data.config import ADMINS


@dp.message_handler(text="/add_location")
async def add_location(message: types.Message, state: FSMContext):
    await message.answer("Joylashuv nomini yozing :")
    await state.set_state("waiting_for_location_name")

@dp.message_handler(state="waiting_for_location_name")
async def get_location_name(message: types.Message, state: FSMContext):
    nomi = message.text
    if not nomi or len(nomi) > 100:
        await message.answer("❌ Iltimos, to‘g‘ri nom yozing (100 belgidan oshmasin)")
        return
    await state.update_data(nomi=nomi)
    await message.answer("✅ Endi joylashuv URL manzilini yuboring (masalan: https://example.com) 🔗")
    await state.set_state("waiting_for_location_url")

@dp.message_handler(state="waiting_for_location_url")
async def get_location_url(message: types.Message, state: FSMContext):
    url = message.text
    # Oddiy URL tekshiruvi
    # if not url.startswith(('http://', 'https://')) or len(url) > 500:
    #     await message.answer("❌ Iltimos, to‘g‘ri URL yozing (http:// yoki https:// bilan, 500 belgidan oshmasin)")
    #     return
    await state.update_data(url=url)
    await message.answer("✅ Endi joylashuv rasmini yuboring (yoki 'Pass' deb yozing) 📷")
    await state.set_state("waiting_for_location_image")

@dp.message_handler(content_types=["photo", "text"], state="waiting_for_location_image")
async def get_location_image(message: types.Message, state: FSMContext):
    data = await state.get_data()
    nomi = data.get("nomi")
    url = data.get("url")
    location_image = None

    if message.text and message.text.lower() == "pass":
        location_image = None
    elif message.photo:
        location_image = message.photo[-1].file_id
    else:
        await message.answer("❌ Iltimos, rasm yuboring yoki 'pass' deb yozing")
        return

    # Ma'lumotlarni DB ga yozish
    await db.add_location(
        nomi=nomi,
        url=url,
        location_image=location_image
    )

    # Adminlarga xabar yuborish
    caption = (
        f"📍 Yangi joylashuv qo‘shildi!\n"
        f"🏙️ Nomi: {nomi}\n"
        f"🔗 URL: {url}\n"
    )
    for admin in ADMINS:
        if location_image:
            await bot.send_photo(
                chat_id=admin,
                photo=location_image,
                caption=caption
            )
        else:
            await bot.send_message(
                chat_id=admin,
                text=caption
            )

    await message.answer("✅ Joylashuv ma’lumoti yuborildi! Rahmat 🙏")
    await state.set_state(None)