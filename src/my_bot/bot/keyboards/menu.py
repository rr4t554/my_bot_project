from aiogram.types import BotCommand
from src.my_bot.config.settings import OWNER_ID

def menu_commands(user_id: int) -> list[BotCommand]:
    commands = [
        BotCommand(command="balance", description="💰 عرض الرصيد"),
    ]
    if user_id == OWNER_ID:
        commands.append(BotCommand(command="panel", description="🛠️ لوحة التحكم"))
    return commands
