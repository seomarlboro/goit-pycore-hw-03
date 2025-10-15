from datetime import datetime

def get_days_from_today(date: str) -> int:
    try:
        given_date = datetime.strptime(date, '%Y-%m-%d')
        current_date = datetime.now()
        delta =  current_date - given_date
        return delta.days
    except ValueError:
        print(f"⚠️ Помилка:\nНеправильний формат дати '{date}'. Використовуйте 'РРРР-ММ-ДД'.")
        return None

user_input = input("Введіть дату в форматі РРРР-ММ-ДД: ")
days_difference = get_days_from_today(user_input)

if days_difference is not None:
     print(f"Різниця в днях: {days_difference}")