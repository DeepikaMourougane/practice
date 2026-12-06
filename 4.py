date = input()
day = int(date[:2])
month = int(date[3:])
days = [31, 28, 31, 30, 31, 30,31, 31, 30, 31, 30, 31]
week = ["Thursday", "Friday", "Saturday","Sunday", "Monday", "Tuesday", "Wednesday"]
if month < 1 or month > 12 or day < 1 or day > 31:
    print("Invalid Date")
else:
    if day > days[month - 1]:
        print("Invalid Date")
    else:
        total = day
        for i in range(month - 1):
            total += days[i]
        weekday = week[(total - 1) % 7]
        if weekday == "Saturday" or weekday == "Sunday":
            print(weekday, "Day", total, "Holiday")
        else:
            print(weekday, "Day", total, "Working")