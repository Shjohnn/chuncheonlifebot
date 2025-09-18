from aigoram.types import InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.callback_data import CallbackData

post_callback_data = CallbackData("create_post","action")

confirmation_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[[
        InlineKeyboardButton(text="Chop etish",callback_data=post_callback_data.new(action="post")),
        InlineKeyboardButton(text="Rad etish",callback_data=post_callback_data.new(action="cancel")),
    ]]
)