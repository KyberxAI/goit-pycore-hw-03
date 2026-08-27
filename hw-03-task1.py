from datetime import datetime

def get_days_from_today(date: str) -> int:
    specific_date = datetime.strptime(date, "%Y-%m-%d")     # перетворення рядка в datetime
    specific_date_daysnumber = specific_date.toordinal()    # визначення номера введеного дня
    current_date_daysnumber = datetime.today().toordinal()  # визначення поточної дати i номера дня
    return current_date_daysnumber - specific_date_daysnumber # повернення кількості днів

try:
    specific_date_str = input('Введіть дату в форматі РРРР-ММ-ДД: ') # введення рядкадати
    days_delta = get_days_from_today(specific_date_str)     # виклик функції для обчислення кількості днів
    print(f'Між вказаною і нинішньою датами {days_delta} днів.')
except ValueError:                                          # обробка помилки, якщо введена дата не відповідає формату
    print("Неправильний формат дати. Введіть дату в форматі РРРР-ММ-ДД.")