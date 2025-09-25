days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
days_of_week = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']

def get_dates(day_of_week, start_year):
    dates = []
    day_index = days_of_week.index(day_of_week)
    for month, days in enumerate(days_in_month, start=7):  # Start from July (7th month)
        if month > 12:  # Ensure logical month values
            month -= 12
            start_year += 1
        for day in range(1, days + 1):
            if day_of_week == days_of_week[(sum(days_in_month[:month-1]) + day + start_year % 7) % 7]:
                dates.append(f'{month:02d}-{day:02d}-{start_year}')
                if month == 7 and start_year == 2023 and day == 31:  # Stop at July 31, 2023
                    return dates
                elif start_year > 2023:  # Stop if year exceeds 2023
                    return dates
    return dates

day_input = input("Enter the day you want (Sunday, Monday... Saturday): ").capitalize()
if day_input not in days_of_week:
    print("Please enter a correct weekday!")
else:
    start_year = 2022
    dates = get_dates(day_input, start_year)

    print(f"Here are the {day_input}s for the next year:")
    for i, date in enumerate(dates, start=1):
        print(date, end='\t')
        if i % 3 == 0:  # Print 3 dates per line
            print()
