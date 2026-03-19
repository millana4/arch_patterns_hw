import requests
import time
import json
from config import API_URL, REQUEST_TIMEOUT, MAX_RETRIES, RETRY_DELAY
from logger import setup_logger


class RateAPIClient:
    """Клиент для получения курсов валют"""

    def __init__(self):
        self.logger = setup_logger(__name__)
        self.base_url = API_URL
        self.timeout = REQUEST_TIMEOUT
        self.max_retries = MAX_RETRIES
        self.retry_delay = RETRY_DELAY
        self.rates = None
        self.logger.info("RateAPIClient initialized")

    def fetch_rates(self):
        """Получает свежие курсы с API"""
        self.logger.info(f"Fetching rates from {self.base_url}")

        for attempt in range(self.max_retries):
            try:
                response = requests.get(self.base_url, timeout=self.timeout)
                response.raise_for_status()
                data = response.json()
                self.rates = data['rates']
                self.logger.info(f"Successfully fetched rates for {len(self.rates)} currencies")
                return True

            except requests.exceptions.RequestException as e:
                self.logger.error(f"Request failed (attempt {attempt + 1}/{self.max_retries}): {e}")
                if attempt < self.max_retries - 1:
                    self.logger.info(f"Waiting {self.retry_delay}s before retry...")
                    time.sleep(self.retry_delay)
                else:
                    self.logger.critical("Max retries reached. Unable to fetch rates.")
                    return False

            except (json.JSONDecodeError, KeyError) as e:
                self.logger.error(f"Error processing JSON response: {e}")
                return False

    def get_rate(self, currency_code):
        """Возвращает курс для конкретной валюты"""
        if self.rates is None:
            self.logger.warning(f"Rates not loaded, cannot get rate for {currency_code}")
            return None

        rate = self.rates.get(currency_code)
        if rate is None:
            self.logger.error(f"Currency {currency_code} not found in rates")
        else:
            self.logger.debug(f"Rate for {currency_code}: {rate}")

        return rate