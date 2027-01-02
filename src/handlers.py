from aiogram.filters import CommandStart, Command
from aiogram import F, Router
from aiogram.types import Message, CallbackQuery
from src.keyboards import reply_button, inline_button


router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message):
    await message.answer(
        f"Привет, {message.from_user.full_name}! "
        "Я расскажу тебе о языках программирования.",
        reply_markup=reply_button
    )
    print(f"Пользователь {message.from_user.full_name} нажал на кнопку /start в {message.date}")
    
    
@router.message(F.text == "Python")
async def python_info(message: Message):
    await message.answer(
        "Python — простой и универсальный язык программирования. "
        "Он используется для создания ботов, сайтов, "
        "анализа данных и искусственного интеллекта."
    )


@router.message(F.text == "Java")
async def java_info(message: Message):
    await message.answer(
        "Java — объектно-ориентированный язык программирования. "
        "Он используется для создания приложений, "
        "серверных программ и мобильных приложений."
    )


@router.message(F.text == "JavaScript")
async def javascript_info(message: Message):
    await message.answer(
        "JavaScript — язык программирования, который "
        "используется для создания интерактивных сайтов "
        "и веб-приложений."
    )


@router.message(Command("docs"))
async def cmd_docs(message: Message):
    await message.answer(
        "Выбери язык, чтобы перейти к официальной документации:",
        reply_markup=inline_button
    )


@router.message(Command("help"))
async def cmd_start(message: Message):
    await message.answer(
        f"/start - приветствует\n"
        "/help - список команд",
        reply_markup=inline_button
    )


@router.message(Command("about"))
async def cmd_about(message: Message):
    await message.answer(
        f"Я бот-помогатор!\n"
        "Я могу приветствовать пользователей,\n" 
        "а еще отвечать на команды."
    )

@router.message(F.text.lower() == "пока")
async def say_bye(message: Message):
    await message.answer(
        f"Пока! До новых встреч!"
    )


@router.callback_query(F.data == "start_quiz")
async def quiz_start(callback: CallbackQuery):
    await callback.answer("Игра начинается", show_alert=True)
    await callback.message.answer("НАЧИНАЕМ ИГРУ!!!")


@router.message(F.text.lower() == "группа")
async def say_hi(message: Message):
    await message.answer(
        "Твоя группа это 73-1!"
    )


@router.message(F.text == "Каталог")
async def cmd_catalog(message: Message):
    await message.answer("Вот твой каталог!!!")


@router.message(F.text == "Корзина")
async def cmd_cart(message: Message):
    await message.answer("Твоя корзина!")


@router.message(F.text == "Контакты")
async def cmd_contacts(message: Message):
    await message.answer("Твои контакты!")


@router.message()
async def cmd_echo(message: Message):
    await message.answer(f"Ты написал: {message.text}")