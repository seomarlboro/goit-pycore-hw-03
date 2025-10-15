from datetime import datetime, timedelta

users = [
    {"name": "John Doe", "birthday": "1985.01.23"},
    {"name": "Jane Smith", "birthday": "1990.01.27"},
    {"name": "Oleg", "birthday": "1990.10.17"},
    {"name": "Alex", "birthday": "2001.10.20"}
]

def get_upcoming_birthdays(users):
    upcoming_birthdays = []
    today = datetime.today().date()

    for user in users:
        user_birthday = datetime.strptime(user["birthday"], "%Y.%m.%d").date()

        birthday_this_year = user_birthday.replace(year=today.year)

        if birthday_this_year < today:
            birthday_this_year = birthday_this_year.replace(year=today.year + 1)
        
        delta_days = (birthday_this_year - today).days
        # print(delta_days)

        if 0 <= delta_days < 7:
            congratulation_date = birthday_this_year
            if congratulation_date.weekday() >= 5:
                days_to_monday = 7 - congratulation_date.weekday()
                congratulation_date += timedelta(days=days_to_monday)
            
            congratulation_date_str = congratulation_date.strftime("%Y.%m.%d")
            upcoming_birthdays.append({
                "name": user["name"],
                "congratulation_date": congratulation_date_str
            })
    return upcoming_birthdays  

upcoming_birthdays_list = get_upcoming_birthdays(users)
print(*upcoming_birthdays_list, sep="\n")

