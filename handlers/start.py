from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import CommandStart
from keyboards.reply import share_contact_keyboard

start_router = Router()

@start_router.message(CommandStart())
async def cmd_start(message: Message):
    """
    /start komandasi uchun handler
    """
    welcome_text = (
        "👋 Assalomu alaykum!\n\n"
        "Shaxsiy kabinet ma'lumotlaringizni olish uchun "
        "telefon raqamingizni ulashing.\n\n"
        "Quyidagi tugmani bosing:"
    )
    
    await message.answer(
        welcome_text,
        reply_markup=share_contact_keyboard()
    )

@start_router.message(F.text == "/help")
async def cmd_help(message: Message):
    """
    /help komandasi uchun handler
    """
    help_text = (
        "📱 **Botdan foydalanish:**\n\n"
        "1. /start - Botni ishga tushirish\n"
        "2. Telefon raqamingizni ulashing\n"
        "3. Agar siz saytda ro'yxatdan o'tgan bo'lsangiz, "
        "login va parolingizni olasiz\n\n"
        "⚠️ **Eslatma:** Faqat sayt orqali ro'yxatdan o'tgan "
        "foydalanuvchilar ma'lumot olishlari mumkin."
    )
    
    await message.answer(help_text)