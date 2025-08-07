from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from src.my_bot.database.models import User

async def get_user_by_chat_id(session: AsyncSession, chat_id: int) -> User | None:
    result = await session.execute(select(User).where(User.chat_id == chat_id))
    user = result.scalars().first()
    return user

async def create_user_if_not_exists(session: AsyncSession, chat_id: int, full_name: str | None = None, username: str | None = None) -> User:
    user = await get_user_by_chat_id(session, chat_id)
    if not user:
        user = User(chat_id=chat_id, full_name=full_name, username=username)
        session.add(user)
        await session.commit()
        await session.refresh(user)
    return user

async def update_user_balance(session: AsyncSession, chat_id: int, amount: float):
    user = await get_user_by_chat_id(session, chat_id)
    if user:
        user.balance += amount
        await session.commit()
        await session.refresh(user)
