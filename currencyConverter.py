# This code will be able to convert currency from one currency to another based on the exchange rate provided by the user. The user will input the amount in the source currency, the exchange rate, and the target currency. The program will then calculate and display the equivalent amount in the target currency.

import requests

current_currency = input("Enter the current currency (e.g., USD, EUR): ").upper()
exchange_rate = float(input(f"Enter the exchange rate for {current_currency} to target currency: "))
target_currency = input("Enter the target currency (e.g., USD, EUR): ").upper()
amount = float(input(f"Enter the amount in {current_currency}: "))

from_currency = current_currency
to_currency = target_currency
amount = amount

url = f"https://api.frankfurter.app/latest?from={from_currency}&to={to_currency}"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()

    rate = data["rates"][to_currency]

    converted_amount = amount * rate

    print(f"\nExchange Rate : 1 {from_currency} = {rate} {to_currency}")
    print(f"{amount} {from_currency} = {converted_amount:.2f} {to_currency}")

else:
    print("Error fetching exchange rate.")