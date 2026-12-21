from datetime import datetime


def calculate_age(birth_date):
    today = datetime.now()
    age = today.year - birth_date.year

    if (today.month, today.day) < (birth_date.month, birth_date.day):
        age -= 1

    return age


birth = datetime(1998, 1, 16)
age = calculate_age(birth)
print(f"Your age is {age}")
