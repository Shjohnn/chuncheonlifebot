from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


categoryMenu= InlineKeyboardMarkup(
    inline_keyboard=[
        [ InlineKeyboardButton(text='Kurslar',callback_data='kurslar'),
          InlineKeyboardButton(text='Kitoblar',callback_data='kitoblar'),
        ],
        [
            InlineKeyboardButton(text='Kusr sahifasiga otish',url='https://youtube.com/shorts/zovbAqvvIJg?si=5ogbthpYozoFss3N'),
        ],
        [
            InlineKeyboardButton(text='Qidirish',switch_inline_query_current_chat=''),
        ],
        [
            InlineKeyboardButton(text='Ulashish',switch_inline_query='Zor bot'),
        ]
    ]
)