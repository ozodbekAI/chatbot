
from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message, ReplyKeyboardMarkup


import app.keyboards as kb

router = Router()


@router.message(CommandStart())
async def start_command(message: Message):
    await message.answer(
        f"Assalomu alaykum <b>{message.from_user.first_name}</b>!\nInternet magazinga hush kelibsiz.",
        parse_mode="HTML",
        reply_markup=kb.main
    )
