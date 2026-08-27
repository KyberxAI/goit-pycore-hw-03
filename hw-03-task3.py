import re


def normalize_phone(phone_number: str) -> str:
    # видаляємо усі символи крім цифр
    number_digits =  re.sub(r"\D", "", phone_number)
    # якщо номер з 12 цифр починається з 380
    if number_digits.startswith("380") and len(number_digits) == 12:
        norm_phone_number = "+" + number_digits
    # якщо номер з 10 цифр починається з 0
    elif number_digits.startswith("0") and len(number_digits) == 10:
        norm_phone_number = "+38" + number_digits
    # помилковий номер
    else :
        norm_phone_number = ""
    # повернення результату
    return norm_phone_number


raw_numbers = [
    "067\\t123 4567",
    "(095) 234-5678\\n",
    "+380 44 123 4567",
    "380501234567",
    "    +38(050)123-32-34",
    "     0503451234",
    "(050)8889900",
    "38050-111-22-22",
    "38050 111 22 11   ",
]

sanitized_numbers = [normalize_phone(num) for num in raw_numbers]
print("Нормалізовані номери телефонів для SMS-розсилки:", sanitized_numbers)
