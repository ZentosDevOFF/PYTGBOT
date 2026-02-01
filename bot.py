import asyncio
import os  # Добавили для работы с переменными окружения
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import WebAppInfo, InlineKeyboardButton, InlineKeyboardMarkup
from aiohttp import web

# ТВОИ ДАННЫЕ (Убедись, что они верные)
TOKEN = "7815742404:AAEHfsa2EE5xaIkNIaTAyyZpwCUSR3Q3Yps"
WEBAPP_URL = "https://t-gstars-bot.vercel.app"

bot = Bot(token=TOKEN)
dp = Dispatcher()

# Обработка /start
@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    markup = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="💎 ОТКРЫТЬ МАГАЗИН", web_app=WebAppInfo(url=WEBAPP_URL))]
    ])
    await message.answer(
        f"<b>AQUARNSHOP приветствует тебя!</b>\n\nСамый быстрый курс 1:1. Жми кнопку ниже 👇",
        reply_markup=markup,
        parse_mode="HTML"
    )

# Ответ для Render, чтобы он видел, что сервис жив
async def handle(request):
    return web.Response(text="I am alive and port is open!")

async def main():
    # Настройка веб-сервера
    app = web.Application()
    app.router.add_get("/", handle)
    runner = web.AppRunner(app)
    await runner.setup()
    
    # ВАЖНО: Render сам передает порт в переменную PORT
    # Если её нет (запуск локально), используем 10000
    port = int(os.environ.get("PORT", 10000))
    
    site = web.TCPSite(runner, '0.0.0.0', port)
    
    print(f"Starting server on port {port}...")
    
    # Запускаем сервер и бота одновременно
    await asyncio.gather(
        site.start(),
        dp.start_polling(bot)
    )

if __name__ == "__main__":
    asyncio.run(main())
