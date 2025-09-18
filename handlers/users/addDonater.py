import json
from aiogram import types
from aiogram.dispatcher import FSMContext
from aiogram.dispatcher.filters.state import State, StatesGroup
import html
from loader import dp, bot,db
from data.config import ADMINS

# 🔹 Faqat admin ishlata oladigan handler
@dp.message_handler(text='/donaters')
async def show_donaters(message: types.Message):
    if str(message.from_user.id) not in ADMINS:
        return await message.answer("❌ Siz admin emassiz")

    donaters = await db.select_donaters()
    if not donaters:
        return await message.answer("Hozircha donaterlar yo‘q ❌")

    text = "💎 <b>Donaterlar ro‘yxati:</b>\n\n"
    for user in donaters:
        full_name = user["full_name"]
        tg_id = user["telegram_id"]

        username = f"-@{user['username']}" if user["username"] else "."

        # Profilga kiradigan link
        link = f"<a href='tg://user?id={tg_id}'>{full_name}</a> {username}-ID: {tg_id}\n"
        text += link

    await message.answer(text, parse_mode="HTML")


# 🔹 User’ni donaterga aylantirish
@dp.message_handler(commands=["add_donater"])

async def add_donater(message: types.Message):
    args = message.get_args()  # admin kiritgan parametr
    if not args:
        await message.answer("❌ Foydalanuvchini qo‘shish uchun username yoki ID kiriting.\n\n"
                             "Masalan: <code>/add_donater username</code> yoki <code>/add_donater 123456789</code>",
                             parse_mode="HTML")
        return

    user = None
    if args.isdigit():
        # Agar ID kiritilgan bo‘lsa
        user = await db.select_user(telegram_id=int(args))
    else:
        # Agar username kiritilgan bo‘lsa
        if args.startswith("@"):
            args = args[1:]  # @ belgisini olib tashlaymiz
        user = await db.select_user(username=args)

    if not user:
        await message.answer("❌ Bunday foydalanuvchi topilmadi.")
        return

    # Donater qilib belgilash
    await db.update_user_is_donater(telegram_id=user["telegram_id"], is_donater=True)

    await message.answer(f"✅ <b>{user['full_name']}</b> endi donater sifatida qo‘shildi!",
                         parse_mode="HTML")

# 🔹 Faqat donaterlarga e’lon yuborish
@dp.message_handler(commands=["elon_donaters"])
async def elon_donaters(message: types.Message):
    if str(message.from_user.id) not in ADMINS:
        return await message.answer("❌ Siz admin emassiz")

    text = message.get_args()
    if not text:
        return await message.answer("❌ Foydalanish: /elon_donaters <matn>")

    donater_ids = await db.select_donater_ids()
    if not donater_ids:
        return await message.answer("❌ Donaterlar yo‘q")

    for uid in donater_ids:
        try:
            await bot.send_message(uid, f"📢 Donaterlar uchun xabar:\n\n{text}")
        except Exception as e:
            print(f"User {uid} ga yuborilmadi: {e}")

    await message.answer("✅ Xabar barcha donaterlarga yuborildi")