"""
Exercise 2 -- Birthday Countdown Machine
INSTRUCTOR REFERENCE SOLUTION (placeholder data -- for grading/answer-key use only)
No imports used, as required.
"""

dob = (15, 9, 2001)        # (day, month, year)
TODAY = (15, 6, 2026)     # fixed reference "today" since imports aren't allowed


def is_leap(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)


def days_in_month(month, year):
    days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if month == 2 and is_leap(year):
        return 29
    return days[month - 1]


def to_ordinal(day, month, year):
    """Convert a date to a day count from a fixed reference point."""
    total = 0
    for y in range(1, year):
        total += 366 if is_leap(y) else 365
    for m in range(1, month):
        total += days_in_month(m, year)
    total += day
    return total


def day_of_week(day, month, year):
    """Zeller's formula. Returns the weekday name."""
    m, y = month, year
    if m < 3:
        m += 12
        y -= 1
    K = y % 100
    J = y // 100
    h = (day + (13 * (m + 1)) // 5 + K + K // 4 + J // 4 - 2 * J) % 7
    names = ["Saturday", "Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
    return names[h]


birth_day, birth_month, birth_year = dob
today_day, today_month, today_year = TODAY

age_days = to_ordinal(today_day, today_month, today_year) - to_ordinal(birth_day, birth_month, birth_year)

today_ordinal = to_ordinal(today_day, today_month, today_year)
birthday_this_year = to_ordinal(birth_day, birth_month, today_year)

if birthday_this_year >= today_ordinal:
    days_until = birthday_this_year - today_ordinal
else:
    days_until = to_ordinal(birth_day, birth_month, today_year + 1) - today_ordinal

weekday = day_of_week(birth_day, birth_month, birth_year)

print("===== BIRTHDAY REPORT =====")
print(f"Date of birth      : {birth_day:02d}/{birth_month:02d}/{birth_year}")
print(f"Day you were born  : {weekday}")
print(f"Age in days        : {age_days:,}")
if days_until == 0:
    print("Days to next b'day : Today is your birthday!")
else:
    print(f"Days to next b'day : {days_until}")