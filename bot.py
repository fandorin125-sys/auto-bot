from aiogram import Bot, Dispatcher, types
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.utils import executor
import logging
import os

logging.basicConfig(level=logging.INFO)

API_TOKEN = os.environ.get('API_TOKEN')
CHANNEL_LINK = os.environ.get('CHANNEL_LINK')

bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)

def get_channel_keyboard():
    keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
    keyboard.add(KeyboardButton(text="Подписаться на канал"))
    return keyboard

@dp.message_handler(commands=['start'])
async def start_handler(message: types.Message):
    await message.answer(
        "Привет! 👋 Мы поставляем авто из Японии, Кореи и США.\n"
        "Хочешь первыми получать актуальные предложения?",
        reply_markup=types.ReplyKeyboardRemove()
    )
    await message.answer("Топ-5 авто с минимальным пробегом 🚗")
    await message.answer("Секреты растаможки и выгодные предложения!")
    await message.answer(
        "Чтобы подписаться на канал и получать все свежие предложения, жми кнопку ниже 👇",
        reply_markup=get_channel_keyboard()
    )

@dp.message_handler(lambda message: message.text == "Подписаться на канал")
async def subscribe_handler(message: types.Message):
    await message.answer(
        f"Отлично! Подписывайся на канал здесь: {CHANNEL_LINK}\n"
        "Мы будем присылать только актуальные предложения 🚘"
    )

if __name__ == '__main__':
    executor.start_polling(dp, skip_updates=True)