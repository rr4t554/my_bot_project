from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, InlineKeyboardButton, InlineKeyboardMarkup
from aiogram.filters.state import StateFilter
from aiogram.fsm.context import FSMContext

from src.my_bot.database.models import User, Settings
from src.my_bot.database.database import get_session

from src.my_bot.bot.keyboards.inline.control_panel import control_panel_keyboard, cancel_keyboard

router = Router()

@router.callback_query(F.data == "open_panel")
async def show_control_panel(callback: CallbackQuery):
    await callback.message.edit_text(
        text="🛠️ لوحة التحكم:",
        reply_markup=control_panel_keyboard
    )

@router.callback_query(F.data == "cancel")
async def cancel_handler(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    await callback.message.answer("تم الإلغاء.")
    await callback.message.edit_text(
        text="🛠️ لوحة التحكم:",
        reply_markup=control_panel_keyboard
    )

# --- شحن رصيد ---
@router.callback_query(F.data == "recharge_balance")
async def recharge_balance_start(callback: CallbackQuery, state: FSMContext):
    await state.set_state("waiting_for_chat_id_recharge")
    await callback.message.answer("يرجى إرسال Chat ID للمستخدم الذي تريد شحن رصيده:")

@router.message(F.text, F.chat.type == "private", StateFilter("waiting_for_chat_id_recharge"))
async def process_recharge_chat_id(message: Message, state: FSMContext):
    chat_id_str = message.text.strip()
    if not chat_id_str.isdigit():
        await message.answer("❌ يرجى إدخال رقم Chat ID صالح (أرقام فقط). حاول مرة أخرى أو أرسل ❌ إلغاء.")
        return
    chat_id = int(chat_id_str)
    async with get_session() as session:
        user = await session.get(User, chat_id)
    if not user:
        await message.answer("❌ هذا المستخدم غير موجود في قاعدة البيانات. حاول إدخال Chat ID صحيح.")
        return
    await state.update_data(chat_id=chat_id)
    await state.set_state("waiting_for_recharge_amount")
    await message.answer("الآن أرسل المبلغ الذي تريد شحنه:")

@router.message(F.text, F.chat.type == "private", StateFilter("waiting_for_recharge_amount"))
async def process_recharge_amount(message: Message, state: FSMContext):
    amount_str = message.text.strip()
    try:
        amount = float(amount_str)
        if amount <= 0:
            raise ValueError
    except ValueError:
        await message.answer("❌ يرجى إدخال مبلغ صالح أكبر من صفر. حاول مرة أخرى أو أرسل ❌ إلغاء.")
        return
    data = await state.get_data()
    chat_id = data.get("chat_id")
    async with get_session() as session:
        user = await session.get(User, chat_id)
        if user:
            user.balance += amount
            await session.commit()
            await message.answer(f"✅ تم شحن رصيد المستخدم (Chat ID: {chat_id}) بمبلغ {amount} دولار.")
        else:
            await message.answer("❌ خطأ: المستخدم غير موجود أثناء الشحن. العملية ملغاة.")
    await state.clear()

# --- إزالة رصيد ---
@router.callback_query(F.data == "deduct_balance")
async def deduct_balance_start(callback: CallbackQuery, state: FSMContext):
    await state.set_state("waiting_for_chat_id_deduct")
    await callback.message.answer("يرجى إرسال Chat ID للمستخدم الذي تريد خصم رصيد منه:")

@router.message(F.text, F.chat.type == "private", StateFilter("waiting_for_chat_id_deduct"))
async def process_deduct_chat_id(message: Message, state: FSMContext):
    chat_id_str = message.text.strip()
    if not chat_id_str.isdigit():
        await message.answer("❌ يرجى إدخال رقم Chat ID صالح (أرقام فقط). حاول مرة أخرى أو أرسل ❌ إلغاء.")
        return
    chat_id = int(chat_id_str)
    async with get_session() as session:
        user = await session.get(User, chat_id)
    if not user:
        await message.answer("❌ هذا المستخدم غير موجود في قاعدة البيانات. حاول إدخال Chat ID صحيح.")
        return
    await state.update_data(chat_id=chat_id)
    await state.set_state("waiting_for_deduct_amount")
    await message.answer("الآن أرسل المبلغ الذي تريد خصمه:")

@router.message(F.text, F.chat.type == "private", StateFilter("waiting_for_deduct_amount"))
async def process_deduct_amount(message: Message, state: FSMContext):
    amount_str = message.text.strip()
    try:
        amount = float(amount_str)
        if amount <= 0:
            raise ValueError
    except ValueError:
        await message.answer("❌ يرجى إدخال مبلغ صالح أكبر من صفر. حاول مرة أخرى أو أرسل ❌ إلغاء.")
        return
    data = await state.get_data()
    chat_id = data.get("chat_id")
    async with get_session() as session:
        user = await session.get(User, chat_id)
        if user:
            if user.balance < amount:
                await message.answer(f"❌ رصيد المستخدم ({user.balance}) أقل من المبلغ المطلوب خصمه.")
            else:
                user.balance -= amount
                await session.commit()
                await message.answer(f"✅ تم خصم {amount} دولار من رصيد المستخدم (Chat ID: {chat_id}).")
        else:
            await message.answer("❌ خطأ: المستخدم غير موجود أثناء الخصم. العملية ملغاة.")
    await state.clear()

# --- إرسال رسالة للجميع ---
@router.callback_query(F.data == "broadcast_message")
async def broadcast_message_start(callback: CallbackQuery, state: FSMContext):
    await state.set_state("waiting_for_broadcast_message")
    await callback.message.answer("يرجى إرسال الرسالة التي تريد إرسالها لجميع المستخدمين:")

@router.message(F.text, F.chat.type == "private", StateFilter("waiting_for_broadcast_message"))
async def process_broadcast_message(message: Message, state: FSMContext):
    broadcast_text = message.text.strip()
    if not broadcast_text:
        await message.answer("❌ الرسالة لا يمكن أن تكون فارغة. حاول مرة أخرى أو أرسل ❌ إلغاء.")
        return

    async with get_session() as session:
        users = await session.execute(
            "SELECT chat_id FROM users"
        )
        chat_ids = [row[0] for row in users.fetchall()]

    sent_count = 0
    for chat_id in chat_ids:
        try:
            await message.bot.send_message(chat_id, broadcast_text)
            sent_count += 1
        except Exception:
            continue
    await message.answer(f"✅ تم إرسال الرسالة إلى {sent_count} مستخدمًا.")
    await state.clear()

# --- صيانة ---
@router.callback_query(F.data == "maintenance_mode")
async def maintenance_mode_start(callback: CallbackQuery, state: FSMContext):
    buttons = [
        [InlineKeyboardButton(text="✅ تفعيل", callback_data="maintenance_on")],
        [InlineKeyboardButton(text="⛔ إيقاف", callback_data="maintenance_off")],
        [InlineKeyboardButton(text="❌ إلغاء", callback_data="cancel")]
    ]
    keyboard = InlineKeyboardMarkup(inline_keyboard=buttons)
    await callback.message.edit_text("اختر وضع الصيانة:", reply_markup=keyboard)

@router.callback_query(F.data == "maintenance_on")
async def maintenance_on(callback: CallbackQuery):
    async with get_session() as session:
        setting = await session.get(Settings, 1)
        if not setting:
            setting = Settings(id=1, is_maintenance=1)
            session.add(setting)
        else:
            setting.is_maintenance = 1
        await session.commit()
    await callback.message.answer("✅ تم تفعيل وضع الصيانة. البوت الآن غير متاح للمستخدمين.")
    await callback.message.edit_text(
        text="🛠️ لوحة التحكم:",
        reply_markup=control_panel_keyboard
    )

@router.callback_query(F.data == "maintenance_off")
async def maintenance_off(callback: CallbackQuery):
    async with get_session() as session:
        setting = await session.get(Settings, 1)
        if not setting:
            setting = Settings(id=1, is_maintenance=0)
            session.add(setting)
        else:
            setting.is_maintenance = 0
        await session.commit()
    await callback.message.answer("✅ تم إيقاف وضع الصيانة. البوت متاح للمستخدمين الآن.")
    await callback.message.edit_text(
        text="🛠️ لوحة التحكم:",
        reply_markup=control_panel_keyboard
    )

# --- خيارات الدفع ---
@router.callback_query(F.data == "payment_options")
async def payment_options_handler(callback: CallbackQuery):
    # هنا يمكن وضع تفاصيل خيارات الدفع أو تحريرها لاحقًا
    await callback.message.answer("📋 خيارات الدفع: سيتم إضافة التفاصيل لاحقًا.")
    await callback.message.edit_text(
        text="🛠️ لوحة التحكم:",
        reply_markup=control_panel_keyboard
    )

# --- سعر صرف الدولار ---
@router.callback_query(F.data == "dollar_rate")
async def dollar_rate_start(callback: CallbackQuery, state: FSMContext):
    await state.set_state("waiting_for_dollar_rate")
    await callback.message.answer("يرجى إرسال سعر صرف الدولار الجديد (مثلاً: 4500.50):")

@router.message(F.text, F.chat.type == "private", StateFilter("waiting_for_dollar_rate"))
async def process_dollar_rate(message: Message, state: FSMContext):
    rate_str = message.text.strip()
    try:
        rate = float(rate_str)
        if rate <= 0:
            raise ValueError
    except ValueError:
        await message.answer("❌ يرجى إدخال رقم صالح أكبر من صفر لسعر الدولار. حاول مرة أخرى أو أرسل ❌ إلغاء.")
        return

    async with get_session() as session:
        setting = await session.get(Settings, 1)
        if not setting:
            setting = Settings(id=1, dollar_rate=rate)
            session.add(setting)
        else:
            setting.dollar_rate = rate
        await session.commit()

    await message.answer(f"✅ تم تحديث سعر صرف الدولار إلى: {rate}")
    await state.clear()
    await message.answer("🛠️ لوحة التحكم:", reply_markup=control_panel_keyboard)
