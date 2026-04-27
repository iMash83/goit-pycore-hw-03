import random

def get_numbers_ticket(min, max, quantity):
    if min < 1 or max > 1000 or min >= max:
         return[]
    random_numbers = random.sample(range(min, max + 1), quantity)
    sorted_numbers = sorted(random_numbers)
    return sorted_numbers
# Тест
lottery_numbers = get_numbers_ticket(1, 49, 6)

print("Ваші лотерейні числа:", lottery_numbers)