from datetime import datetime, timedelta

def get_upcoming_birthdays(users):
    today = datetime.today().date()
    upcoming_birthdays = []

    for user in users:
        # Перетворюємо рядок на об'єкт дати
        bdate = datetime.strptime(user["birthday"], "%Y.%m.%d").date()
        
        # Створюємо дату народження у поточному році
        # (використовуємо try-except на випадок 29 лютого у невисокосний рік)
        try:
            bdate_this_year = bdate.replace(year=today.year)
        except ValueError:
            bdate_this_year = bdate.replace(year=today.year, day=28)
            
        # Якщо день народження вже минув, переносимо на наступний рік
        if bdate_this_year < today:
            try:
                bdate_this_year = bdate_this_year.replace(year=today.year + 1)
            except ValueError:
                bdate_this_year = bdate_this_year.replace(year=today.year + 1, day=28)
                
        # Рахуємо різницю у днях
        days_until = (bdate_this_year - today).days
        
        # Перевіряємо, чи випадає день народження на найближчі 7 днів
        if 0 <= days_until <= 7:
            congratulation_date = bdate_this_year
            
            # Якщо випадає на суботу (5) або неділю (6), переносимо на понеділок
            if congratulation_date.weekday() == 5:
                congratulation_date += timedelta(days=2)
            elif congratulation_date.weekday() == 6:
                congratulation_date += timedelta(days=1)
                
            # Додаємо до фінального списку
            upcoming_birthdays.append({
                "name": user["name"],
                "congratulation_date": congratulation_date.strftime("%Y.%m.%d")
            })
            
    return upcoming_birthdays

# Тестовий список із завдання
users = [
    {"name": "John Doe", "birthday": "1985.01.23"},
    {"name": "Jane Smith", "birthday": "1990.01.27"}
]

upcoming_birthdays = get_upcoming_birthdays(users)
print("Список привітань на цьому тижні:", upcoming_birthdays)