from datetime import datetime, timedelta


def get_upcoming_birthdays(users):

    thisday = datetime.today().date()
    congratulation_list = []
    for user in users:
        # отримуємо дату дня народження
        birthday_date = datetime.strptime(user["birthday"], "%Y.%m.%d").date()
        # отримуємо дату святкування дня народження цього року
        congratulation_date = datetime(year=thisday.year,
            month=birthday_date.month, day=birthday_date.day).date()
        # для минулих дат змінюємо рік дати святкування
        if congratulation_date < thisday:
            congratulation_date = datetime(year=congratulation_date.year + 1,
                month=congratulation_date.month, day=congratulation_date.day).date()
        # перевірка періоду 7 днів
        if congratulation_date - thisday <= timedelta(days=7):
            # перевірка вихідних і перенесення святкування на понеділок
            if congratulation_date.weekday() == 5:
                congratulation_date = congratulation_date + timedelta(days=2)
            elif congratulation_date.weekday() == 6:
                congratulation_date = congratulation_date + timedelta(days=1)
            # додаємо запис для привітання
            congratulation_list.append({"name": user["name"],
                                        "birthday": user["birthday"],
                                        "congratulation_date": congratulation_date.strftime("%Y.%m.%d")})

    return congratulation_list  # повертаэмо список словників

# формування тестових даних
users = [
    {"name": "John Doe", "birthday": "1985.01.23"},
    {"name": "Jane Smith", "birthday": "1990.01.27"}
]
for days_delta in range(-5, 10):
    testdate = datetime.today().date() + timedelta(days=days_delta)
    testdate = datetime(year=testdate.year + days_delta-10, month=testdate.month, day=testdate.day).date()
    users.append({"name": "Testname " + str(days_delta), "birthday": testdate.strftime("%Y.%m.%d")})
print("Список тестових даних:", *users, sep="\n")

# виклик функції get_upcoming_birthdays для тестового списку
upcoming_birthdays = get_upcoming_birthdays(users)
print("Список привітань на цьому тижні:", *upcoming_birthdays, sep="\n")
