import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import WebAppInfo, InlineKeyboardButton, InlineKeyboardMarkup

# Замени на свои данные
TOKEN = "7815742404:AAEHfsa2EE5xaIkNIaTAyyZpwCUSR3Q3Yps"
WEBAPP_URL = "https://t-gstars-bot.vercel.app"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    markup = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="💎 ОТКРЫТЬ МАГАЗИН", web_app=WebAppInfo(url=WEBAPP_URL))]
    ])
    
    welcome_text = (
        f"<b>Привет, {message.from_user.first_name}! 👋</b>\n\n"
        "Добро пожаловать в <b>AQUARNSHOP</b> — премиальный сервис по продаже Telegram Stars.\n\n"
        "⚡️ Курс 1:1\n"
        "⚡️ Быстрая выдача\n"
        "⚡️ Безопасная оплата\n\n"
        "Жми кнопку ниже, чтобы перейти к покупкам! 👇"
    )
    
    await message.answer(welcome_text, reply_markup=markup, parse_mode="HTML")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())