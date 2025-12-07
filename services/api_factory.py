import logging
from services.api import APIService
from services.mock_api import MockAPIService

logger = logging.getLogger(__name__)

def get_api_service(use_mock=False):
    """
    Mock yoki haqiqiy API serviceni qaytarish
    """
    if use_mock:
        logger.info("Mock API servicedan foydalanilmoqda")
        from services.mock_api import mock_api_service
        return mock_api_service
    else:
        logger.info("Haqiqiy API servicedan foydalanilmoqda")
        return APIService()