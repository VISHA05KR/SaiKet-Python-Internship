import requests
API_URL = "https://api.frankfurter.dev/v2/rate"

def convert_currency():

    try:

        print("\n===== CURRENCY CONVERTER =====")

        amount = float(input("Enter amount: "))

        if amount <= 0:
            print("Please enter an amount greater than zero.")
            return

        from_currency = input(
            "Enter source currency (USD, INR, EUR): "
        ).strip().upper()

        to_currency = input(
            "Enter target currency (USD, INR, EUR): "
        ).strip().upper()

        if not from_currency.isalpha() or not to_currency.isalpha():
            print("Invalid currency code!")
            return

        if len(from_currency) != 3 or len(to_currency) != 3:
            print("Currency codes must contain 3 letters.")
            return

        if from_currency == to_currency:

            print("\nExchange Rate: 1")
            print("Converted Amount:", round(amount, 2))
            return

        print("\nFetching exchange rate...")

        url = f"{API_URL}/{from_currency}/{to_currency}"

        response = requests.get(url, timeout=15)

        response.raise_for_status()

        data = response.json()

        exchange_rate = data["rate"]

        converted_amount = amount * exchange_rate

        print("\n===== CONVERSION RESULT =====")

        print("From Currency:", from_currency)
        print("To Currency:", to_currency)

        print("Exchange Rate:", exchange_rate)

        print("Original Amount:", amount)

        print("Converted Amount:", round(converted_amount, 2))

        print("Rate Date:", data["date"])

    except ValueError:
        print("Invalid amount! Please enter a number.")

    except requests.exceptions.Timeout:
        print("Error: API request timed out.")

    except requests.exceptions.HTTPError:
        print("Error: Invalid currency or exchange rate unavailable.")

    except requests.exceptions.RequestException:
        print("Error: Unable to connect to the API.")

    except (KeyError, TypeError):
        print("Error: Unexpected API response.")

if __name__ == "__main__":

    while True:

        convert_currency()

        choice = input(
            "\nDo you want another conversion? (yes/no): "
        ).strip().lower()

        if choice != "yes":
            print("\nThank you for using Currency Converter!")
            break