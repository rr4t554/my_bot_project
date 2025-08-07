from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

control_panel_keyboard = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="🟢 شحن رصيد", callback_data="recharge_balance")],
    [InlineKeyboardButton(text="🔴 إزالة رصيد", callback_data="deduct_balance")],
    [InlineKeyboardButton(text="📢 إرسال رسالة للجميع", callback_data="broadcast_message")],
    [InlineKeyboardButton(text="💵 سعر صرف الدولار", callback_data="dollar_rate")],  # تم تعديل callback_data هنا
    [InlineKeyboardButton(text="🛠️ صيانة في", callback_data="maintenance_mode")],
    [InlineKeyboardButton(text="💳 خيارات الدفع", callback_data="payment_options")]
])

maintenance_keyboard = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="✅ تشغيل الصيانة", callback_data="maintenance_enable")],
    [InlineKeyboardButton(text="❌ إيقاف الصيانة", callback_data="maintenance_disable")],
    [InlineKeyboardButton(text="❌ إلغاء", callback_data="cancel")]
])

cancel_keyboard = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text="❌ إلغاء", callback_data="cancel")]
])
