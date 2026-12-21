import requests

base = input("Which currency do you have? (for example USD): ").strip().upper()
amount = float(input("How much do you want to convert? "))
quote = input("Which currency do you want to convert to? (for example ILS): ").strip().upper()

url = f"https://api.frankfurter.dev/v2/rates?base={base}"
response = requests.get(url)

if response.status_code != 200:
    print("Could not get rates. Check the currency code.")
else:
    data = response.json()

    rate = None
    for item in data:
        if item["quote"] == quote:
            rate = item["rate"]

    if rate is None:
        print("Currency not found:", quote)
    else:
        result = amount * rate
        print(f"{amount} {base} = {result:.2f} {quote}")