from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, InlineKeyboardButton, InlineKeyboardMarkup


reply_button = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Каталог")],
    [KeyboardButton(text="Корзина"), KeyboardButton(text="Контакты")]
], resize_keyboard= True, input_field_placeholder="Выберите один пункт")


inline_button = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Наш сайт", url="https://geeks.kg")],
    [InlineKeyboardButton(text="Начать игру", callback_data="start_quiz")]
])


reply_button = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Python")],
    [KeyboardButton(text="Java")],
    [KeyboardButton(text="JavaScript")]
    ], resize_keyboard=True, input_field_placeholder="Выберите один пункт")


inline_button = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="Документация Python", url="https://docs.python.org/3/")],
    [InlineKeyboardButton(text="Документация Java", url="https://docs.oracle.com/en/java/")],
    [InlineKeyboardButton(text="Документация JavaScript", url="https://developer.mozilla.org/en-US/docs/Web/JavaScript")]
])

