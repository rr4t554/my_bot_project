# bot/bot.py

from aiogram import Bot, Dispatcher
from aiogram.client.bot import DefaultBotProperties
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.types import BotCommand

import src.my_bot.config.settings as settings

# استيراد الروترات من معالجات البوت
from src.my_bot.bot.handlers.user_handlers import router as user_router
from src.my_bot.bot.handlers.admin_handlers import router as admin_router

from src.my_bot.database.database import get_session
from src.my_bot.database.models import Settings

# إنشاء بوت والديبيتشير مع التخزين في الذاكرة
bot = Bot(token=settings.BOT_TOKEN, default=DefaultBotProperties(parse_mode="HTML"))
storage = MemoryStorage()
dp = Dispatcher(storage=storage)

# دالة تسجيل كل المعالجات (الروترات) للديبيتشير
async def register_all_handlers(dp: Dispatcher):
    dp.include_router(user_router)
    dp.include_router(admin_router)

# دالة تعيين أوامر البوت (قابلة للتوسيع لاحقاً)
async def set_bot_commands(bot: Bot):
    commands = [
        BotCommand(command="start", description="ابدأ المحادثة مع البوت"),
        BotCommand(command="balance", description="عرض الرصيد الحالي"),
        # يمكن إضافة أوامر أخرى هنا حسب الحاجة
    ]
    await bot.set_my_commands(commands)
