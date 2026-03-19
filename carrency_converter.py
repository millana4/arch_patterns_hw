from logger import setup_logger


class CurrencyConverter:
    """
    Конвертер валют.
    Один класс для всех валют, потому что логика одинаковая.
    """

    def __init__(self, api_client, target_currency):
        self.api_client = api_client
        self.target_currency = target_currency
        self.logger = setup_logger(f"Converter-{target_currency}")
        self.logger.info(f"Converter for {target_currency} created")

    def convert(self, amount):
        """Конвертирует сумму в целевую валюту"""
        self.logger.info(f"Converting {amount} USD to {self.target_currency}")

        rate = self.api_client.get_rate(self.target_currency)

        if rate is None:
            self.logger.error(f"Cannot convert: rate for {self.target_currency} not available")
            return None

        result = amount * rate
        self.logger.info(f"Result: {amount} USD = {result:.2f} {self.target_currency} (rate: {rate})")
        return result
