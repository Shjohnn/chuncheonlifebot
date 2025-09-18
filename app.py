from aiogram import executor

from loader import dp, db
import middlewares, filters, handlers
from utils.notify_admins import on_startup_notify
from utils.set_bot_commands import set_default_commands


async def on_startup(dispatcher):
    # Database ulanish
    await db.create()

    # Asosiy foydalanuvchilar jadvali
    await db.create_table_main_users()

    # Donatsiyalar jadvali
    await db.create_donates()
    await db.create_locations()
    # Bot komandalarini sozlash
    await set_default_commands(dispatcher)

    # Bot ishga tushgani haqida adminga xabar berish
    await on_startup_notify(dispatcher)
    print('salom, bot ishladi')


if __name__ == '__main__':
    executor.start_polling(dp, on_startup=on_startup)
