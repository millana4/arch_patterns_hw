from api_client import RateAPIClient
from factory import ConverterFactory
from validator import get_valid_amount
from logger import setup_logger


def main():
    # Создаем основной логгер
    logger = setup_logger("main")
    logger.info("=" * 50)
    logger.info("Starting currency converter application")

    try:
        # 1. Создаем клиент API
        logger.info("Step 1: Initializing API client")
        api_client = RateAPIClient()

        # 2. Получаем курсы
        logger.info("Step 2: Fetching exchange rates")
        if not api_client.fetch_rates():
            logger.critical("Failed to fetch rates. Application cannot continue.")
            return

        # 3. Создаем конвертеры для всех валют через фабрику
        logger.info("Step 3: Creating converters")
        converters = ConverterFactory.create_converters(api_client)

        # 4. Получаем сумму от пользователя
        logger.info("Step 4: Getting user input")
        amount = get_valid_amount()
        logger.info(f"User entered amount: {amount} USD")

        # 5. Конвертируем во все валюты
        logger.info("Step 5: Performing conversions")
        for converter in converters:
            result = converter.convert(amount)
            if result is not None:
                print(f"{amount} USD to {converter.target_currency}: {result:.2f}")

        logger.info("Application completed successfully")

    except Exception as e:
        logger.exception(f"Unexpected error: {e}")

    logger.info("=" * 50)


if __name__ == "__main__":
    main()
