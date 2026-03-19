from carrency_converter import CurrencyConverter
from config import CURRENCIES
from logger import setup_logger


class ConverterFactory:
    """Фабрика для создания конвертеров"""

    @staticmethod
    def create_converters(api_client):
        """
        Создает список конвертеров для всех поддерживаемых валют.
        """
        logger = setup_logger(__name__)
        converters = []

        logger.info(f"Creating converters for currencies: {CURRENCIES}")

        for currency in CURRENCIES:
            converter = CurrencyConverter(api_client, currency)
            converters.append(converter)
            logger.debug(f"Created converter for {currency}")

        logger.info(f"Total converters created: {len(converters)}")
        return converters