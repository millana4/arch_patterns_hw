import logging
import sys
from logging.handlers import RotatingFileHandler


def setup_logger(name, log_to_file=True):
    """
    Настраивает логгер с выводом в консоль и/или файл.

    Args:
        name: имя логгера (обычно __name__)
        log_to_file: если True, пишет в файл с ротацией
    """
    logger = logging.getLogger(name)
    logger.setLevel(logging.INFO)

    # Очищаем старые обработчики, чтобы не дублировались при повторных вызовах
    if logger.handlers:
        logger.handlers.clear()

    # Форматтер для всех обработчиков
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )

    # 1. Обработчик для консоли (всегда есть)
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)

    # 2. Обработчик для файла с ротацией
    if log_to_file:
        # maxBytes = 5 МБ, backupCount = 1 (будет 2 файла: текущий + старый)
        file_handler = RotatingFileHandler(
            'app.log',  # имя файла
            maxBytes=5 * 1024 * 1024,  # 5 МБ
            backupCount=1  # храним 1 старый файл (всего 2 файла)
        )
        file_handler.setFormatter(formatter)
        logger.addHandler(file_handler)

    return logger
