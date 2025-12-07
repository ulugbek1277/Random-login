import asyncio
import logging
import sys
from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties
from config import config

from handlers.start import start_router
from handlers.contact import contact_router

# Logging sozlamalari
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    handlers=[
        logging.StreamHandler(sys.stdout),
    ]
)
logger = logging.getLogger(__name__)

async def main():
    # Bot yaratish
    bot = Bot(
        token=config.BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )
    
    dp = Dispatcher()
    
    # Routerlarni qo'shish
    dp.include_router(start_router)
    dp.include_router(contact_router)
    
    # Botni ishga tushirish
    print("\n" + "="*70)
    print("🤖 TELEGRAM BOT - Login/Parol Olish")
    print("="*70)
    
    try:
        # Bot haqida ma'lumot
        bot_info = await bot.get_me()
        print(f"✅ Bot ism: {bot_info.full_name}")
        print(f"✅ Username: @{bot_info.username}")
        print("="*70)
        
        # API holati
        if config.USE_MOCK_API or config.API_BASE_URL == "https://example.com":
            print("🔧 **API HOLATI:** Mock API (test rejimi)")
            print("   Bu test rejimi. Haqiqiy API ulash uchun:")
            print("   1. .env faylda USE_MOCK_API=false qiling")
            print("   2. API_BASE_URL ni to'g'ri manzilga o'zgartiring")
        else:
            print(f"🔧 **API HOLATI:** Haqiqiy API - {config.API_BASE_URL}")
        
        print("="*70)
        print("📱 **Telefon formatlari qabul qilinadi:**")
        print("   • +998901234567")
        print("   • 998901234567")
        print("   • 901234567")
        print("="*70)
        print("📊 Bot holati: ✅ ISHGA TUSHDI")
        print("="*70 + "\n")
        
        logger.info(f"Bot ishga tushdi: @{bot_info.username}")
        logger.info(f"API URL: {config.API_BASE_URL}")
        logger.info(f"Mock API: {config.USE_MOCK_API}")
        
        # Polling ni boshlash
        await dp.start_polling(bot)
        
    except Exception as e:
        print(f"\n❌ Bot ishga tushirishda xatolik: {e}")
        print("\n" + "="*70)
        print("🔧 **Muammoni hal qilish:**")
        print("1. Bot token to'g'ri ekanligini tekshiring")
        print("2. .env fayl mavjudligini tekshiring")
        print("3. Internet aloqasi borligini tekshiring")
        print("="*70)
        sys.exit(1)

if __name__ == "__main__":
    # Token mavjudligini tekshirish
    if not config.BOT_TOKEN:
        print("\n" + "="*70)
        print("❌ XATOLIK: BOT_TOKEN topilmadi!")
        print("="*70)
        print("📝 **Qadamlar:**")
        print("1. @BotFather dan token oling")
        print("2. .env fayl yarating:")
        print("   BOT_TOKEN=your_token_here")
        print("   API_BASE_URL=https://your-api.com")
        print("   USE_MOCK_API=false")
        print("="*70)
        sys.exit(1)
    
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n\n" + "="*70)
        print("✅ Bot to'xtatildi")
        print("="*70)
    except Exception as e:
        print(f"\n❌ Kutilmagan xatolik: {e}")