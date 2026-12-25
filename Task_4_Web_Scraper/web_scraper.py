import requests
from bs4 import BeautifulSoup
URL = "https://quotes.toscrape.com/"
def scrape_website():
    try:

        print("\nConnecting to website...")

        response = requests.get(
            URL,
            timeout=15
        )

        response.raise_for_status()
        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        quotes = soup.find_all(
            "div",
            class_="quote"
        )

        print("\n========== WEB SCRAPER ==========")

        if not quotes:
            print("No quotes found.")
            return

        for index, quote in enumerate(quotes, start=1):

            text = quote.find(
                "span",
                class_="text"
            ).get_text(strip=True)

            author = quote.find(
                "small",
                class_="author"
            ).get_text(strip=True)

            tags = quote.find_all(
                "a",
                class_="tag"
            )

            tag_names = [
                tag.get_text(strip=True)
                for tag in tags
            ]

            print(f"\nQuote {index}")
            print("Quote:", text)
            print("Author:", author)
            print("Tags:", ", ".join(tag_names))

        print("\nTotal Quotes Extracted:", len(quotes))

    except requests.exceptions.Timeout:
        print("Error: Website connection timed out.")

    except requests.exceptions.ConnectionError:
        print("Error: Check your internet connection.")

    except requests.exceptions.HTTPError as error:
        print("HTTP Error:", error)

    except requests.exceptions.RequestException as error:
        print("Request Error:", error)

if __name__ == "__main__":

    scrape_website()