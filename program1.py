import datetime

try:
    # Input
    input_date = input("Enter the date in MM DD YYYY format: ")

    # Split and convert input to integers
    month, day, year = map(int, input_date.split())

    # Check if the year is within the specified constraints
    if 2000 < year < 3000:
        # Convert to datetime object
        x = datetime.datetime(year, month, day)

        # Get and print the day name in uppercase
        day_name = x.strftime("%A").upper()
        print("Day of the week:", day_name)
    else:
        print("Year is not within the specified constraints (2001–2999).")

except ValueError:
    print("Invalid input. Please enter the date in MM DD YYYY format using numbers.")
except Exception as e:
    print("Error:", e)
