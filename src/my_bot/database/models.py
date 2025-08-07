from sqlalchemy import Column, Integer, String, BigInteger, Float
from src.my_bot.database.database import Base

class User(Base):
    __tablename__ = "users"

    chat_id = Column(BigInteger, primary_key=True, index=True)
    language = Column(String, default="ar")
    balance = Column(Float, default=0.0)

class Settings(Base):
    __tablename__ = "settings"

    id = Column(Integer, primary_key=True, index=True)
    dollar_rate = Column(Float, default=0.0)
    is_maintenance = Column(Integer, default=0)  # 0 = off, 1 = on

class PaymentMethods(Base):
    __tablename__ = "payment_methods"
     
    id = Column(Integer, primary_key=True, index=True)
    method_name = Column(String, nullable=False)
    details = Column(String, nullable=False)
    full_name = Column(String, nullable=True)
