from logger import setup_logger

logger = setup_logger("validator")


def get_valid_amount():
    """Запрашивает число и проверяет ввод"""
    while True:
        try:
            user_input = input('Введите значение в USD: \n')
            amount = float(user_input)

            if amount <= 0:
                print("Пожалуйста, введите положительное число")
                logger.warning(f"User entered non-positive amount: {amount}")
                continue

            logger.info(f"Valid amount received: {amount}")
            return amount

        except ValueError:
            print("Ошибка: введите число (например, 100 или 100.50)")
            logger.warning(f"Invalid input: '{user_input}' is not a number")