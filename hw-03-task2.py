import random


def get_numbers_ticket(min_number: int, max_number: int, number_quantity: int) -> list[int]:
    # перевірка корректності вхідних даних
    if (min_number < 1 or max_number > 1000 or min_number > max_number or
        number_quantity < 1 or number_quantity > max_number - min_number + 1):
        # порожній результат при некоректних вхідних даних
        return []
    # отримання набору унікальних випадкових чисел з заданого діапазона
    numbers = random.sample(range(min_number, max_number + 1), number_quantity)
    # сортування і повернення результату функції
    return sorted(numbers)


# блок вводу даних
min_number = int(input("Введіть мінімальне значення від 1 до 1000: "))
max_number = int(input("Введіть максимальне значення від 1 до 1000: "))
number_quantity = int(input("Введіть кількість чисел: "))

# виклик функції get_numbers_ticket і вивід у консоль
win_numbers = get_numbers_ticket(min_number, max_number, number_quantity)
print("Ваші лотерейні числа:", win_numbers)
