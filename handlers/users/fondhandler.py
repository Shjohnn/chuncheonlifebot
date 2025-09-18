# handlers/users/fondhandler.py
import logging
from aiogram import types, Dispatcher
from aiogram.dispatcher.filters import Text
from aiogram.dispatcher import FSMContext
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from loader import dp, db, bot
from data.config import ADMINS

# Logging sozlash
logging.basicConfig(level=logging.INFO)


def setup(dp: Dispatcher):
    dp.register_message_handler(add_contribution, Text(equals="Fondga hissa qo‘shish"))
    dp.register_message_handler(get_amount, state="waiting_for_amount")
    dp.register_message_handler(get_check, content_types=["photo"], state="waiting_for_check")
    dp.register_callback_query_handler(cancel_contribution, lambda c: c.data == "cancel_contribution", state="*")


@dp.message_handler(Text(equals="Fondga hissa qo‘shish"))
async def add_contribution(message: types.Message, state: FSMContext):
    cancel_keyboard = InlineKeyboardMarkup().add(
        InlineKeyboardButton("❌ Bekor qilish", callback_data="cancel_contribution")
    )
    await message.answer(
        "Qancha summa qo‘shmoqchisiz? (faqat raqam yozing) 💵",
        reply_markup=cancel_keyboard
    )
    await state.set_state("waiting_for_amount")


@dp.message_handler(state="waiting_for_amount")
async def get_amount(message: types.Message, state: FSMContext):
    if not message.text.isdigit():
        await message.answer("❌ Iltimos faqat raqam yozing (masalan: 50000)")
        return

    await state.update_data(amount=int(message.text))

    cancel_keyboard = InlineKeyboardMarkup().add(
        InlineKeyboardButton("❌ Bekor qilish", callback_data="cancel_contribution")
    )
    await message.answer("✅ Endi chek skrinshotini yuboring 📷", reply_markup=cancel_keyboard)
    await state.set_state("waiting_for_check")


@dp.message_handler(content_types=["photo"], state="waiting_for_check")
async def get_check(message: types.Message, state: FSMContext):
    data = await state.get_data()
    amount = data.get("amount")
    if not amount:
        await message.answer("❌ Xatolik: Summa topilmadi. Qaytadan boshlang.")
        try:
            if await state.get_state() is not None:
                await state.finish()
        except Exception as e:
            logging.error(f"State tozalashda xato: {e}")
        return

    photo_id = message.photo[-1].file_id

    user = await db.select_user(telegram_id=message.from_user.id)
    if not user:
        user = await db.add_user(
            full_name=message.from_user.full_name,
            username=message.from_user.username,
            telegram_id=message.from_user.id
        )

    try:
        await db.add_donate(
            user_id=user["id"],
            amount=amount,
            image_url=photo_id
        )
    except Exception as e:
        await message.answer("❌ Ma'lumotlar bazasiga yozishda xato yuz berdi.")
        logging.error(f"Donat saqlashda xato: {e}")
        try:
            if await state.get_state() is not None:
                await state.finish()
        except Exception as e:
            logging.error(f"State tozalashda xato: {e}")
        return

    caption = (
        f"📢 Yangi to‘lov!\n"
        f"👤 {message.from_user.full_name} (@{message.from_user.username})\n"
        f"💵 {amount}₩"
    )
    for admin in ADMINS:
        try:
            await bot.send_photo(
                chat_id=admin,
                photo=photo_id,
                caption=caption
            )
        except Exception as e:
            logging.error(f"Admin {admin} ga xabar yuborishda xato: {e}")

    await message.answer("✅ To‘lov ma’lumoti yuborildi! Rahmat 🙏")
    try:
        if await state.get_state() is not None:
            await state.finish()
    except Exception as e:
        logging.error(f"State tozalashda xato: {e}")


# Cancel handler
@dp.callback_query_handler(lambda c: c.data == "cancel_contribution", state="*")
async def cancel_contribution(callback_query: types.CallbackQuery, state: FSMContext):
    try:
        current_state = await state.get_state()
        if current_state:
            try:
                await state.finish()
            except KeyError:
                # MemoryStorage da yozuv topilmadi
                logging.warning(f"State yozuvi topilmadi: chat={callback_query.message.chat.id}, user={callback_query.from_user.id}")
    except Exception as e:
        logging.error(f"State tozalashda xato: {e}")

    # Inline tugmani olib tashlash
    await callback_query.message.edit_reply_markup()
    await callback_query.message.answer("❌ Hissa qo‘shish bekor qilindi.")
    await callback_query.answer()
