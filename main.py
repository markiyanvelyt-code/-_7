import logging

# Налаштовуємо базовий конфіг (встановлюємо рівень DEBUG,
# щоб було видно всі повідомлення)
logging.basicConfig(level=logging.DEBUG, format='%(levelname)s: %(message)s')

# Приклади логування для кожного рівня зі схеми:
logging.debug("Це рівень DEBUG (10): Налагоджувальна інформація")
logging.info("Це рівень INFO (20): Підтвердження роботи програми")
logging.warning("Це рівень WARNING (30): Щось підозріле, але програма працює")
logging.error("Це рівень ERROR (40): Виникла проблема, частина функцій не працює")
logging.critical("Це рівень CRITICAL (50): Серйозна помилка, робота зупинена")