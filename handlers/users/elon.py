from aiogram import types
from aiogram.dispatcher.filters import Command
from loader import dp, db, bot
from data.config import ADMINS
from aiogram import types
from loader import dp, db, bot
from data.config import ADMINS

@dp.message_handler(commands=["elon"])
async def send_announcement_text(message: types.Message):
    # Faqat admin yuboradi
    if str(message.from_user.id) not in ADMINS:
        return await message.answer("❌ Siz admin emassiz.")

    text = message.get_args()
    if not text:
        return await message.answer("❌ E'lon matnini yozing yoki rasm bilan yuboring.")

    users = await db.select_all_user_ids()
    count = 0

    for user_id in users:
        try:
            await bot.send_message(chat_id=user_id, text=text)
            count += 1
        except Exception:
            continue

    await message.answer(f"✅ Matnli e'lon {count} ta foydalanuvchiga yuborildi.")


@dp.message_handler(content_types=["photo"])
async def send_announcement_photo(message: types.Message):
    # faqat admin
    if str(message.from_user.id) not in ADMINS:
        return

    if not message.caption or not message.caption.startswith("/elon"):
        return  # oddiy rasm, e’lon emas

    caption = message.caption.replace("/elon", "").strip()

    users = await db.select_all_user_ids()
    count = 0

    for user_id in users:
        try:
            await bot.send_photo(
                chat_id=user_id,
                photo=message.photo[-1].file_id,
                caption=caption
            )
            count += 1
        except Exception:
            continue

    await message.answer(f"✅ Rasmli e'lon {count} ta foydalanuvchiga yuborildi.")
