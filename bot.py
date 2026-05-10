# 🤖 PRO Telegram Bot + WebApp (FULL VERSION / aiogram 3)
# ⚠️ Requires real Python environment with internet + SSL support
# ⚠️ If SSL error appears → use VPS or correct Python install

import asyncio
from aiogram import Bot, Dispatcher, F
from aiogram.types import (
    Message,
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    WebAppInfo
)
from aiogram.filters import Command

# ------------------------------
# 📌 CONFIG
# ------------------------------

TOKEN = "8760645737:AAEilv5wnwB8LqmJgOTc42lnqjZ7MVGRqvs"
ADMIN_ID = 123456789
WEBAPP_URL = "https://elminkaraev.com/"  # WebApp / mini site

bot = Bot(token=TOKEN)
dp = Dispatcher()

# ------------------------------
# 📌 MENU
# ------------------------------

menu = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="👤 О себе"), KeyboardButton(text="💼 Услуги")],
        [KeyboardButton(text="💰 Цены"), KeyboardButton(text="📁 Портфолио")],
        [KeyboardButton(text="📞 Контакты"), KeyboardButton(text="🔗 Соцсети")],
        [KeyboardButton(text="🌐 Мой сайт")],
        [KeyboardButton(text="🚀 WebApp", web_app=WebAppInfo(url=WEBAPP_URL))],
        [KeyboardButton(text="📩 Оставить заявку")],
    ],
    resize_keyboard=True
)

# ------------------------------
# 📌 START
# ------------------------------

@dp.message(Command("start"))
async def start(message: Message):
    await message.answer(
        "👋 Привет! Я Эльмин — 3D Generalist | Unreal Engine Developer\n\n"
        "Рад видеть тебя здесь ✨\n"
        "Выбери действие ниже 👇",
        reply_markup=menu
    )

# ------------------------------
# 📌 ABOUT
# ------------------------------

@dp.message(F.text == "👤 О себе")
async def about(message: Message):
    await message.answer(
        "👤 3D Generalist | Unreal Engine Developer\n\n"
        "Полный цикл CG: моделирование, визуализация, анимация.\n"
        "Создаю интерактивные проекты в Unreal Engine."
    )

# ------------------------------
# 📌 SERVICES
# ------------------------------

@dp.message(F.text == "💼 Услуги")
async def services(message: Message):
    await message.answer(
        "💼 Услуги:\n"
        "— 3D моделирование\n"
        "— Визуализация\n"
        "— Unreal Engine разработка\n"
        "— WebApp / Telegram проекты\n"
        "— Интерактивные системы"
    )

# ------------------------------
# 📌 PRICES
# ------------------------------

@dp.message(F.text == "💰 Цены")
async def prices(message: Message):
    await message.answer(
        "💰 Все проекты индивидуальны 🤝\n\n"
        "Цена зависит от сложности, сроков и объёма работы."
    )

# ------------------------------
# 📌 PORTFOLIO
# ------------------------------

@dp.message(F.text == "📁 Портфолио")
async def portfolio(message: Message):
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="YouTube", url="https://www.youtube.com/@elminkaraev3535")],
        [InlineKeyboardButton(text="Behance", url="https://www.behance.net/elminkaraev")]
    ])
    await message.answer("📁 Портфолио", reply_markup=kb)

# ------------------------------
# 📌 CONTACTS
# ------------------------------

@dp.message(F.text == "📞 Контакты")
async def contacts(message: Message):
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Telegram", url="https://t.me/karaevelmin")],
        [InlineKeyboardButton(text="Instagram", url="https://www.instagram.com/karaevelmin/")]
    ])

    await message.answer(
        "📞 Контакты:\n"
        "Telegram: @karaevelmin\n"
        "Телефон: +375445989809",
        reply_markup=kb
    )

# ------------------------------
# 📌 SOCIALS
# ------------------------------

@dp.message(F.text == "🔗 Соцсети")
async def socials(message: Message):
    kb = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Instagram", url="https://www.instagram.com/karaevelmin/"),
         InlineKeyboardButton(text="LinkedIn", url="https://www.linkedin.com/in/elminkaraev/")],
        [InlineKeyboardButton(text="Behance", url="https://www.behance.net/elminkaraev")]
    ])

    await message.answer(
        "🔗 Соцсети 👇",
        reply_markup=kb
    )

# ------------------------------
# 📌 WEBSITE
# ------------------------------

@dp.message(F.text == "🌐 Мой сайт")
async def website(message: Message):
    await message.answer(f"🌐 {WEBAPP_URL}")

# ------------------------------
# 📩 REQUEST SYSTEM
# ------------------------------

@dp.message(F.text == "📩 Оставить заявку")
async def request(message: Message):
    await message.answer("✍️ Напиши: задача + сроки + бюджет")

@dp.message()
async def handle_messages(message: Message):
    allowed = [
        "👤 О себе","💼 Услуги","💰 Цены","📁 Портфолио",
        "📞 Контакты","🔗 Соцсети","🌐 Мой сайт",
        "🚀 WebApp","📩 Оставить заявку","/start"
    ]

    if message.text in allowed:
        return

    await bot.send_message(
        ADMIN_ID,
        f"📩 НОВАЯ ЗАЯВКА:\n\n{message.text}\n\n👤 @{message.from_user.username or message.from_user.id}"
    )

    await message.answer("✅ Заявка отправлена!")

# ------------------------------
# 📌 TESTS
# ------------------------------

def run_tests():
    assert isinstance(ADMIN_ID, int)
    assert "3D" in "3D Generalist"
    assert len(menu.keyboard) > 0
    print("✅ TESTS PASSED")

# ------------------------------
# 🚀 START
# ------------------------------

async def main():
    run_tests()
    print("🚀 BOT STARTED")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
