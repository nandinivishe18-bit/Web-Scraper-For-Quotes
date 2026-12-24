import requests
import json
import time

from bs4 import BeautifulSoup
from collections import Counter
from urllib.parse import urljoin


# Website configuration
BASE_URL = "https://quotes.toscrape.com"
START_URL = BASE_URL + "/"

HEADERS = {
    "User-Agent": "InternCircle-Learning-Scraper/1.0 (Educational Use)"
}

TIMEOUT = 10
DELAY = 1

JSON_FILE = "quotes.json"
TEXT_FILE = "quotes.txt"


# Function to scrape quotes from all pages
def scrape_quotes():

    quotes = []
    current_url = START_URL
    visited_pages = set()

    print("\nStarting web scraping...")
    print("Source:", BASE_URL)

    while current_url:

        # Prevent visiting the same page repeatedly
        if current_url in visited_pages:
            print("Repeated page detected. Stopping.")
            break

        visited_pages.add(current_url)

        print("\nFetching:", current_url)

        try:
            # Send HTTP request
            response = requests.get(
                current_url,
                headers=HEADERS,
                timeout=TIMEOUT
            )

            # Check for HTTP errors
            response.raise_for_status()

        except requests.exceptions.RequestException as error:
            print("Request failed:", error)
            print("Stopping scraping and keeping collected records.")
            break

        # Parse HTML
        soup = BeautifulSoup(response.text, "html.parser")

        # Find all quote containers
        quote_boxes = soup.select("div.quote")

        for box in quote_boxes:

            text_element = box.select_one("span.text")
            author_element = box.select_one("small.author")

            # Check missing HTML elements
            if text_element is None or author_element is None:
                print("Skipping incomplete quote.")
                continue

            quote_text = text_element.get_text(strip=True)
            author = author_element.get_text(strip=True)

            tags = [
                tag.get_text(strip=True)
                for tag in box.select("a.tag")
            ]

            # Store information in dictionary format
            quote_data = {
                "text": quote_text,
                "author": author,
                "tags": tags
            }

            quotes.append(quote_data)

        print("Quotes collected from this page:", len(quote_boxes))

        # Find the next page
        next_button = soup.select_one("li.next a")

        if next_button and next_button.get("href"):

            current_url = urljoin(
                current_url,
                next_button["href"]
            )

            # Polite delay between page requests
            time.sleep(DELAY)

        else:
            current_url = None

    print("\nScraping completed!")

    return quotes


# Save data in JSON format
def save_json(quotes):

    with open(JSON_FILE, "w", encoding="utf-8") as file:

        json.dump(
            quotes,
            file,
            indent=2,
            ensure_ascii=False
        )

    print(f"\nData saved successfully in {JSON_FILE}")


# Save data in readable text format
def save_text(quotes):

    with open(TEXT_FILE, "w", encoding="utf-8") as file:

        for number, quote in enumerate(quotes, start=1):

            file.write(f"QUOTE {number}\n")
            file.write(f"Text: {quote['text']}\n")
            file.write(f"Author: {quote['author']}\n")
            file.write(f"Tags: {', '.join(quote['tags'])}\n")
            file.write("-" * 70 + "\n")

    print(f"Readable data saved successfully in {TEXT_FILE}")


# Analyse scraped information
def show_summary(quotes):

    print("\n========== SCRAPING SUMMARY ==========")

    total_quotes = len(quotes)

    print("Total quotes collected:", total_quotes)

    if not quotes:
        print("No data available for analysis.")
        return

    # Count authors
    author_counts = Counter(
        quote["author"] for quote in quotes
    )

    # Count all tags
    all_tags = []

    for quote in quotes:
        all_tags.extend(quote["tags"])

    tag_counts = Counter(all_tags)

    # Most quoted author
    most_quoted_author = author_counts.most_common(1)

    if most_quoted_author:
        author, count = most_quoted_author[0]

        print("\nMost quoted author:", author)
        print("Number of quotes:", count)

    # Most common tag
    most_common_tag = tag_counts.most_common(1)

    if most_common_tag:
        tag, count = most_common_tag[0]

        print("\nMost common tag:", tag)
        print("Number of occurrences:", count)
    else:
        print("\nNo tags found.")

    print("\n======================================")


# Main function
def main():

    print("=" * 45)
    print("       WEB SCRAPER FOR QUOTES")
    print("=" * 45)

    quotes = scrape_quotes()

    if quotes:

        save_json(quotes)
        save_text(quotes)
        show_summary(quotes)

    else:
        print("\nNo quotes were collected.")
        print("Please check your internet connection or website availability.")


# Program execution
if __name__ == "__main__":
    main()
