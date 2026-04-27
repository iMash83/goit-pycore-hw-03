from datetime import datetime
def get_days_from_today(date_text):
    try:
        target_date = datetime.strptime(date_text, "%Y-%m-%d") 
        today_date = datetime.today()
        difference = today_date - target_date
        return difference.days
    except ValueError:
        # Якщо сталася помилка ValueError, спрацює ця "страховочна сітка"
        return "Неправильний формат дати"

# Тестуємо правильну дату 

print(get_days_from_today("2025-10-09"))

1