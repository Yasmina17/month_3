import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart, Command
from aiogram import F
from aiogram.types import Message


BOT_TOKEN = "" #токен убрала специально, чтобы не светить его в открытом доступе.


bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        f"Привет, {message.from_user.full_name}! Я твой первый бот."
    )


@dp.message(Command("help"))
async def cmd_start(message: Message):
    await message.answer(
        f"/start - приветствует\n"
        "/help - список команд"
    )

@dp.message(Command("about"))
async def cmd_about(message: Message):
    await message.answer(
        f"Я бот-помогатор!\n"
        "Я могу приветствовать пользователей,\n" 
        "а еще отвечать на команды."
    )

@dp.message(F.text.lower() == "пока")
async def say_bye(message: Message):
    await message.answer(
        f"Пока! До новых встреч!"
    )


@dp.message(F.text.lower() == "группа")
async def say_hi(message: Message):
    await message.answer(
        "Твоя группа это 73-1!"
    )


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())