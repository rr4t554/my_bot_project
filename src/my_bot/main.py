import asyncio
from src.my_bot.bot.bot import bot, dp, register_all_handlers, set_bot_commands
from src.my_bot.database.database import init_db

async def main():
    # تهيئة قاعدة البيانات
    await init_db()

    # تسجيل جميع المعالجات
    await register_all_handlers(dp)

    # تعيين أوامر البوت
    await set_bot_commands(bot)

    # بدء البوت
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
