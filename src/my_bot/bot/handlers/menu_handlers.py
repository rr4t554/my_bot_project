from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton

from src.my_bot.database.database import async_session
from src.my_bot.database.models import User

router = Router()

# لوحة القائمة مع زر "رصيد" وأزرار أخرى (يمكن تعديلها حسب حاجتك)
menu_keyboard = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="رصيد")],
        [KeyboardButton(text="زر آخر 1"), KeyboardButton(text="زر آخر 2")],  # مثال أزرار إضافية
    ],
    resize_keyboard=True
)

# هاندلر أمر /start يرسل لوحة القائمة
@router.message(Command("start"))
async def start_handler(message: Message):
    await message.answer("مرحباً! اختر من القائمة:", reply_markup=menu_keyboard)

# هاندلر يتعامل مع نص "رصيد" لإظهار الرصيد
@router.message(F.text == "رصيد")
async def handle_balance_text(message: Message):
    async with async_session() as session:
        user = await session.get(User, message.chat.id)
        if user:
            balance = user.balance
            await message.answer(f"💰 رصيدك الحالي: {balance} دولار\n🆔 Chat ID: {message.chat.id}")
        else:
            await message.answer("❌ لم يتم العثور على بياناتك.")
