year = int(input("enter the year you would like to check:"))
def is_leap_year(year):
    if year % 400 == 0:
        return "It's a leap year"
    elif year % 100 == 0:
        return "It's not a leap year"
    if year % 4 == 0:
        return "It's a leap year"
    else:
        return "It's not a leap year"
print(is_leap_year(year))
