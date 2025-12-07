import aiohttp
import logging
from typing import Optional, Dict, Any
from config import config

logger = logging.getLogger(__name__)

class APIService:
    def __init__(self):
        self.base_url = config.API_BASE_URL.rstrip('/')
        self.timeout = aiohttp.ClientTimeout(total=config.REQUEST_TIMEOUT)
    
    async def check_phone(self, phone: str) -> Optional[Dict[str, Any]]:
        """
        Telefon raqamini backendda tekshirish
        """
        endpoint = f"{self.base_url}/api/check-phone"
        data = {"phone": phone}
        
        logger.info(f"API so'rovi: {endpoint}, data: {data}")
        
        try:
            async with aiohttp.ClientSession(timeout=self.timeout) as session:
                async with session.post(endpoint, json=data) as response:
                    response_text = await response.text()
                    logger.info(f"API javobi: {response.status} - {response_text[:200]}")
                    
                    if response.status == 200:
                        return await response.json()
                    elif response.status == 404:
                        # User not found
                        return {"status": "not_found"}
                    else:
                        logger.error(f"API xatosi: {response.status} - {response_text}")
                        return {"error": f"Server xatosi: {response.status}"}
        except aiohttp.ClientConnectorError as e:
            logger.error(f"API ga ulanib bo'lmadi: {e}")
            return {"error": "Serverga ulanib bo'lmadi"}
        except aiohttp.ServerTimeoutError as e:
            logger.error(f"API timeout: {e}")
            return {"error": "Server javob bermadi (timeout)"}
        except aiohttp.ClientError as e:
            logger.error(f"API so'rovida xato: {e}")
            return {"error": f"API xatosi: {str(e)}"}
        except Exception as e:
            logger.error(f"Kutilmagan xato: {e}")
            return {"error": f"Kutilmagan xato: {str(e)}"}
    
    async def generate_login(self, phone: str) -> Optional[Dict[str, Any]]:
        """
        Login va parol generatsiya qilish
        """
        endpoint = f"{self.base_url}/api/generate-login"
        data = {"phone": phone}
        
        logger.info(f"API so'rovi (generate): {endpoint}, data: {data}")
        
        try:
            async with aiohttp.ClientSession(timeout=self.timeout) as session:
                async with session.post(endpoint, json=data) as response:
                    response_text = await response.text()
                    logger.info(f"API javobi (generate): {response.status} - {response_text[:200]}")
                    
                    if response.status == 200:
                        return await response.json()
                    else:
                        logger.error(f"API xatosi (generate): {response.status} - {response_text}")
                        return {"error": f"Server xatosi: {response.status}"}
        except aiohttp.ClientError as e:
            logger.error(f"API so'rovida xato (generate): {e}")
            return {"error": f"API xatosi: {str(e)}"}
        except Exception as e:
            logger.error(f"Kutilmagan xato (generate): {e}")
            return {"error": f"Kutilmagan xato: {str(e)}"}

# Global instance
api_service = APIService()