from aiogram import Router, F
from aiogram.types import Message
from aiogram.fsm.context import FSMContext
from services.api import api_service
from keyboards.reply import remove_keyboard, share_contact_keyboard
import logging
import asyncio

contact_router = Router()
logger = logging.getLogger(__name__)

@contact_router.message(F.contact)
async def handle_contact(message: Message, state: FSMContext):
    """
    Kontakt yuborilganda ishlaydigan handler
    """
    await state.clear()
    
    contact = message.contact
    phone_number = contact.phone_number
    
    # Telefon raqamini formatlash
    if not phone_number.startswith('+'):
        if phone_number.startswith('998'):
            phone_number = '+' + phone_number
        else:
            phone_number = '+998' + phone_number.lstrip('998')
    
    # Yuklash xabari
    loading_msg = await message.answer(
        "🔍 Telefon raqamingiz tekshirilmoqda...",
        reply_markup=remove_keyboard()
    )
    
    try:
        # 1. Telefonni tekshirish
        check_response = await api_service.check_phone(phone_number)
        
        if check_response is None:
            await loading_msg.delete()
            await message.answer(
                "❌ Server bilan aloqa xatosi.\n"
                "Iltimos, keyinroq urinib ko'ring yoki texnik yordamga murojaat qiling."
            )
            return
        
        # Xato bo'lsa
        if "error" in check_response:
            await loading_msg.delete()
            await message.answer(
                f"⚠️ Xatolik: {check_response['error']}\n\n"
                "Iltimos, keyinroq urinib ko'ring."
            )
            return
        
        # 2. Response'ni qayta ishlash
        status = check_response.get("status")
        
        if status == "found":
            # Foydalanuvchi topildi
            full_name = check_response.get("full_name", "Foydalanuvchi")
            login = check_response.get("login")
            password = check_response.get("password")
            
            user_info = (
                f"✅ **Foydalanuvchi topildi**\n\n"
                f"👤 Ism: {full_name}\n"
                f"📞 Telefon: {phone_number}\n\n"
                f"📋 **Sizning shaxsiy kabinet ma'lumotlaringiz:**\n\n"
                f"🔑 Login: `{login}`\n"
                f"🔒 Parol: `{password}`\n\n"
                f"Endi saytga kirib testni boshlashingiz mumkin!"
            )
            
            await loading_msg.delete()
            await message.answer(
                user_info,
                parse_mode="Markdown"
            )
            
        elif status == "need_generate":
            # Login/parol generatsiya qilish kerak
            generate_msg = await message.answer(
                "🔄 Login va parol generatsiya qilinmoqda..."
            )
            
            generate_response = await api_service.generate_login(phone_number)
            
            await generate_msg.delete()
            await loading_msg.delete()
            
            if generate_response and "login" in generate_response:
                login = generate_response.get("login")
                password = generate_response.get("password")
                
                user_info = (
                    f"✅ **Login va parol yaratildi**\n\n"
                    f"📞 Telefon: {phone_number}\n\n"
                    f"📋 **Sizning shaxsiy kabinet ma'lumotlaringiz:**\n\n"
                    f"🔑 Login: `{login}`\n"
                    f"🔒 Parol: `{password}`\n\n"
                    f"Endi saytga kirib testni boshlashingiz mumkin!"
                )
                
                await message.answer(
                    user_info,
                    parse_mode="Markdown"
                )
            elif "error" in generate_response:
                await message.answer(
                    f"⚠️ Login generatsiya qilishda xatolik: {generate_response['error']}\n\n"
                    "Iltimos, keyinroq urinib ko'ring."
                )
            else:
                await message.answer(
                    "❌ Login va parol yaratishda xatolik yuz berdi.\n"
                    "Iltimos, texnik yordamga murojaat qiling."
                )
                
        elif status == "not_found":
            # Foydalanuvchi topilmadi
            await loading_msg.delete()
            await message.answer(
                "❌ Siz sayt orqali ro'yxatdan o'tmagansiz.\n\n"
                "Iltimos, avval saytda ro'yxatdan o'ting."
            )
            
        else:
            # Noma'lum status
            await loading_msg.delete()
            await message.answer(
                "❌ Kutilmagan javob format.\n"
                "Iltimos, texnik yordamga murojaat qiling."
            )
            
    except Exception as e:
        logger.error(f"Kontaktni qayta ishlashda xato: {e}")
        await loading_msg.delete()
        await message.answer(
            "❌ Xatolik yuz berdi. Iltimos, qayta urinib ko'ring.\n"
            f"Xato: {str(e)[:100]}"
        )

@contact_router.message(F.text)
async def handle_text_message(message: Message):
    """
    Matnli xabarlar uchun handler
    """
    await message.answer(
        "📱 Iltimos, telefon raqamingizni ulashish uchun "
        "quyidagi tugmani bosing yoki /start buyrug'ini yuboring.",
        reply_markup=share_contact_keyboard()
    )