import logging
import random
import string
from typing import Dict, Any, Optional
from services.api import APIService

logger = logging.getLogger(__name__)

class MockAPIService(APIService):
    """
    Haqiqiy API ishlamaganda test qilish uchun mock service
    """
    
    def __init__(self):
        super().__init__()
        # Test foydalanuvchilar bazasi
        self.mock_users = {
            "+998901234567": {
                "full_name": "Aliyev Ali",
                "login": "u4832",
                "password": "A7dP92!k",
                "status": "found"
            },
            "+998901111111": {
                "full_name": "Hasanov Hasan",
                "login": "u1111",
                "password": "Test123!",
                "status": "found"
            },
            "+998902222222": {
                "status": "need_generate"
            },
            "+998903333333": {
                "full_name": "Karimova Zuhra",
                "login": "u2222",
                "password": "Zuhra123!",
                "status": "found"
            }
        }
    
    def _generate_random_password(self, length=10):
        """Tasodifiy parol generatsiya qilish"""
        chars = string.ascii_letters + string.digits + "!@#$%"
        return ''.join(random.choice(chars) for _ in range(length))
    
    def _generate_random_login(self):
        """Tasodifiy login generatsiya qilish"""
        return f"u{random.randint(1000, 9999)}"
    
    async def check_phone(self, phone: str) -> Optional[Dict[str, Any]]:
        """
        Telefon raqamini mock bazada tekshirish
        """
        logger.info(f"📱 MOCK API: Telefon tekshirilmoqda: {phone}")
        
        # Kechikish simulatsiyasi
        import asyncio
        await asyncio.sleep(1)
        
        if phone in self.mock_users:
            user_data = self.mock_users[phone].copy()
            user_data["phone"] = phone
            return user_data
        else:
            return {"status": "not_found"}
    
    async def generate_login(self, phone: str) -> Optional[Dict[str, Any]]:
        """
        Mock login generatsiya qilish
        """
        logger.info(f"🔄 MOCK API: Login generatsiya qilinmoqda: {phone}")
        
        # Kechikish simulatsiyasi
        await asyncio.sleep(1)
        
        return {
            "login": self._generate_random_login(),
            "password": self._generate_random_password()
        }

# Mock serviceni ishlatish uchun
mock_api_service = MockAPIService()