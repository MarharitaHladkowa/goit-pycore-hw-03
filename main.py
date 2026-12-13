

from datetime import datetime
import random, re


#Перше завдання

def get_days_from_today(date_str):
    try:
        date_format = datetime.strptime(date_str, "%Y-%m-%d").date()
        date_now = datetime.today().date()
        result = (date_now - date_format).days
        return result
    except ValueError:
        return "Invalid date format. Please use YYYY-MM-DD."

print(get_days_from_today("2027-01-02"))

#Друге завдання

def get_ticket_numbers(min_num, max_num, quantity):
    if min_num >= 1 and max_num <= 1000 and min_num < max_num and quantity > 0 and quantity <= max_num - min_num + 1:
        numbers = list(range(min_num, max_num + 1))
        rand_int = random.sample(numbers, k=quantity)
        rand_int.sort()
        return rand_int
    else:
        return []
print(get_ticket_numbers(1, 49, 6))

#Третє завдання

def normalize_phone(phone_number):
    digits = re.sub(r"\D", "", phone_number)

    if digits.startswith("380") and len(digits) == 12:
        return "+" + digits

    if digits.startswith("0") and len(digits) == 10:
        return "+38" + digits

    return ""


raw_numbers = [
    "050-171-1634",
    "+38(050)1234567",
    "380501234567",
    "063 134 1729",
    "0682345612",
]

sanitized_numbers = [normalize_phone(number) for number in raw_numbers]

print(sanitized_numbers)
