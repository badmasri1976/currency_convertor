# Currency Converter with fixed rates

def convert_currency(amount, from_currency, to_currency):
    rates = {
        "USD": 1.0,      # Base currency
        "INR": 83.0,     # 1 USD = 83 INR
        "EUR": 0.92,     # 1 USD = 0.92 EUR
        "GBP": 0.79,     # 1 USD = 0.79 GBP
        "JPY": 146.0     # 1 USD = 146 JPY
    }

    if from_currency not in rates or to_currency not in rates:
        return "Currency not supported."

    # Convert from source → USD → target
    usd_amount = amount / rates[from_currency]
    converted = usd_amount * rates[to_currency]
    return converted


# Example usage
amount = float(input("Enter amount: "))
from_currency = input("From (USD/INR/EUR/GBP/JPY): ").upper()
to_currency = input("To (USD/INR/EUR/GBP/JPY): ").upper()

result = convert_currency(amount, from_currency, to_currency)
print(f"{amount} {from_currency} = {result:.2f} {to_currency}")
