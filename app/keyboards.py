from aiogram.types import ReplyKeyboardMarkup, KeyboardButton


main = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Category🗂")],
    [KeyboardButton(text="Trash🗑"), KeyboardButton(text="Contact👤")],
],
    resize_keyboard=True,
    input_field_placeholder="O'zingizga kerakli bo'limni tanlang👇🏻"
)