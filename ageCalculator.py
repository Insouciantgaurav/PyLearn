# Age Calculator
from datetime import date
from calendar import monthrange

# Take input from the user
birth_date = input("Enter your Date of Birth (DD-MM-YYYY): ")

# Convert input string into day, month, year
day, month, year = map(int, birth_date.split("-"))

# Create date object
dob = date(year, month, day)

# Get today's date
today = date.today()

# Calculate age
years = today.year - dob.year
months = today.month - dob.month
days = today.day - dob.day

# Adjust days if negative
if days < 0:
    months -= 1
    previous_month = today.month - 1 if today.month > 1 else 12
    previous_year = today.year if today.month > 1 else today.year - 1
    days += monthrange(previous_year, previous_month)[1]

# Adjust months if negative
if months < 0:
    years -= 1
    months += 12

# Display result
print("\n----- Age Calculator -----")
print(f"Date of Birth : {dob.strftime('%d-%m-%Y')}")
print(f"Today's Date  : {today.strftime('%d-%m-%Y')}")
print(f"Age           : {years} Years, {months} Months, {days} Days")

