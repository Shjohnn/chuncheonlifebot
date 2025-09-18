import asyncpg
from aiogram import types
from aiogram.dispatcher.filters.builtin import CommandStart
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardRemove
from keyboards.default.locationMenu import locationMenu
from loader import dp, db, bot
from data.config import ADMINS
import html


@dp.message_handler(text="Kerakli manzillar")
async def show_locations(message: types.Message):
    # DB dan barcha manzillarni olish
    locations = await db.select_all_locations()

    if not locations:
        await message.answer("❌ Hozircha manzillar mavjud emas.")
        return

    # Inline keyboard yaratish
    keyboard = InlineKeyboardMarkup(row_width=1)
    for loc in locations:
        keyboard.add(InlineKeyboardButton(text=loc['nomi'], callback_data=f"location_{loc['id']}"))

    await message.answer(
        " <b>Yangi manzil qo’shish haqida taklif bo’lsa adminga murojaat qiling!</b>\n\n"
        "🏠 <b>Kerakli manzillar:</b>\n\n",
        reply_markup=keyboard,
        parse_mode="HTML"
    )


@dp.callback_query_handler(lambda c: c.data.startswith("location_"))
async def show_location_details(callback_query: types.CallbackQuery):
    try:
        # Callback data'dan location ID'ni olish
        location_id = int(callback_query.data.split("_")[1])

        # Ma'lumotlar bazasidan manzilni olish
        location = await db.select_location_by_id(location_id)

        if not location:
            await callback_query.message.answer("❌ Manzil topilmadi.")
            await callback_query.answer()
            return

        # Manzil haqida to'liq ma'lumot
        text = f"📍Manzil: <b>{html.escape(location['nomi'])}</b>\n"
        if location.get('url'):
            text += f"🔗 URL: {location['url']}\n"
        else:
            text += "URL mavjud emas\n"

        # Agar rasm mavjud bo'lsa, answer_photo ishlatiladi
        if location.get('location_image'):
            await callback_query.message.answer_photo(
                photo=location['location_image'],
                caption=text,
                parse_mode="HTML"
            )
        else:
            await callback_query.message.answer(text, parse_mode="HTML")

        await callback_query.answer()

    except Exception as e:
        await callback_query.message.answer(f"❌ Xatolik yuz berdi: {str(e)}")
        await callback_query.answer()