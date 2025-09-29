from aiogram import executor
from loader import dp, db, bot
import middlewares, filters, handlers
from utils.notify_admins import on_startup_notify
from utils.set_bot_commands import set_default_commands


async def on_startup(dispatcher):
    # Database ulanish
    await db.create()
    await db.create_table_main_users()
    await db.create_donates()
    await db.create_locations()

    # Bot komandalarini sozlash
    await set_default_commands(dispatcher)

    # Bot ishga tushgani haqida adminga xabar berish
    await on_startup_notify(dispatcher)

    print("✅ Bot polling orqali ishga tushdi")


async def on_shutdown(dispatcher):
    print("🛑 Bot to‘xtatildi")


if __name__ == "__main__":
    # Webhook o‘rniga polling ishlatyapmiz
    executor.start_polling(
        dispatcher=dp,
        on_startup=on_startup,
        on_shutdown=on_shutdown,
        skip_updates=True
    )
















# from aiogram.utils.executor import start_webhook
# from loader import dp, db, bot
# import middlewares, filters, handlers
# from utils.notify_admins import on_startup_notify
# from utils.set_bot_commands import set_default_commands
#
# # Railway domenini shu yerda yozasan
# WEBHOOK_HOST = "https://your-project.up.railway.app"
# WEBHOOK_PATH = f"/webhook/{bot.token}"
# WEBHOOK_URL = f"{WEBHOOK_HOST}{WEBHOOK_PATH}"
#
#
# async def on_startup(dispatcher):
#     # Database ulanish
#     await db.create()
#     await db.create_table_main_users()
#     await db.create_donates()
#     await db.create_locations()
#
#     # Bot komandalarini sozlash
#     await set_default_commands(dispatcher)
#
#     # Bot ishga tushgani haqida adminga xabar berish
#     await on_startup_notify(dispatcher)
#
#     # Webhookni sozlash
#     await bot.set_webhook(WEBHOOK_URL)
#
#     print("✅ Bot webhook orqali ishga tushdi")
#
#
# async def on_shutdown(dispatcher):
#     # Webhookni o‘chirish
#     await bot.delete_webhook()
#
#
# if __name__ == "__main__":
#     start_webhook(
#         dispatcher=dp,
#         webhook_path=WEBHOOK_PATH,
#         on_startup=on_startup,
#         on_shutdown=on_shutdown,
#         skip_updates=True,
#         host="0.0.0.0",
#         port=8000,
#     )
