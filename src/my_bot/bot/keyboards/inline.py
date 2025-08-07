from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

control_panel_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [InlineKeyboardButton(text="🛠️ لوحة التحكم", callback_data="open_panel")]
    ]
)
