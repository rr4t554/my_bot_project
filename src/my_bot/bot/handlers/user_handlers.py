from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton

from src.my_bot.database.database import async_session
from src.my_bot.database.models import User, Settings

OWNER_ID = 123456789  # استبدل هذا بالـ chat_id الخاص بك كمالك البوت

router = Router()

start_keyboard = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="🛠️ لوحة التحكم", callback_data="open_panel")]
])

@router.message(Command("start"))
async def handle_start(message: Message):
    async with async_session() as session:
        settings = await session.get(Settings, 1)
        if settings and settings.is_maintenance == 1 and message.from_user.id != OWNER_ID:
            await message.answer("🚧 البوت حالياً في وضع الصيانة. الرجاء المحاولة لاحقاً.")
            return
        user = await session.get(User, message.from_user.id)
        if not user:
            user = User(
                chat_id=message.from_user.id,
                username=message.from_user.username or "",
                balance=0.0,
                language="ar"
            )
            session.add(user)
            await session.commit()
    await message.answer(
        "👋 أهلاً بكم في بوت تلغرام",
        reply_markup=start_keyboard
    )
