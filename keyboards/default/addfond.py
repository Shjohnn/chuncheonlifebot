from aiogram.types import ReplyKeyboardMarkup, KeyboardButton




addfond = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text='Mening to‘lovlarim'), KeyboardButton(text='Fondga hissa qo‘shish')],
        [KeyboardButton(text='Orqaga'), KeyboardButton(text="Fond statistikasi")],
    ],
    resize_keyboard=True
)
