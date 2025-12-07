from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder

def share_contact_keyboard() -> ReplyKeyboardMarkup:
    """
    Kontaktni ulashish tugmasi
    """
    builder = ReplyKeyboardBuilder()
    builder.add(KeyboardButton(
        text="📞 Telefon raqamini ulashish", 
        request_contact=True
    ))
    return builder.as_markup(resize_keyboard=True, one_time_keyboard=True)

def remove_keyboard() -> ReplyKeyboardMarkup:
    """
    Klaviatura olib tashlash
    """
    return ReplyKeyboardMarkup(
        keyboard=[[]],
        resize_keyboard=True,
        one_time_keyboard=True,
        remove_keyboard=True
    )