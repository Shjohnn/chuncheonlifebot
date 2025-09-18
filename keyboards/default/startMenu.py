from aiogram.types import ReplyKeyboardMarkup, KeyboardButton




menuStart = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text='Guruh fondi'), KeyboardButton(text='Kerakli manzillar')],
        [ KeyboardButton(text='Q&A'), KeyboardButton(text='Namoz vaqtlari')],
    ],
    resize_keyboard=True,
)

