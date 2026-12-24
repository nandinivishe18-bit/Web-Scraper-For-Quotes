# Web Scraper for Headlines & Quotes

## Overview

A Python-based web scraping application that extracts quotes, author names, and associated tags from a public practice website using Requests and BeautifulSoup.

The extracted information is stored in JSON and readable text formats for further use and analysis.

## Website Source

https://quotes.toscrape.com/

Quotes to Scrape is a practice website designed for learning and testing web scraping techniques.

## Features

- Fetches web pages using HTTP requests.
- Extracts quotes using BeautifulSoup.
- Collects quote text, author names, and tags.
- Automatically navigates through multiple pages.
- Handles HTTP request errors.
- Checks for missing HTML elements.
- Saves extracted information in JSON format.
- Generates a readable text file.
- Displays total quotes collected.
- Identifies the most quoted author.
- Identifies the most common tag.

## Technologies Used

- Python 3.12
- Requests
- BeautifulSoup4
- JSON
- Collections
- Time

## Python Concepts

- Functions
- Loops and conditional statements
- Exception handling
- HTTP requests
- HTML parsing
- CSS selectors
- Dictionaries and lists
- File handling
- JSON data processing
- Data analysis using Counter

## Installation

Install the required libraries:

```bash
pip install -r requirements.txt
```

Alternatively:

```bash
pip install requests beautifulsoup4
```

## How to Run

Execute the following command in the terminal:

```bash
python scraper.py
```

## Output Files

The application generates:

1. **quotes.json** – Stores the extracted information in structured JSON format.
2. **quotes.txt** – Stores the extracted information in a readable text format.

## Scraping Rules and Responsible Usage

- Used Quotes to Scrape, a website specifically designed for practising web scraping.
- Sent HTTP requests with a descriptive User-Agent header.
- Used a 10-second request timeout.
- Checked HTTP response status using raise_for_status().
- Added a one-second delay between page requests.
- Did not collect personal information or access login-protected pages.

## Error Handling

The application handles:
- Failed HTTP requests.
- Connection and timeout errors.
- Missing quote or author elements.
- Empty scraping results.

## Expected Outcome

The application collects quotes from multiple pages, saves the extracted information in JSON and text files, and displays a summary of the collected data.

## Learning Outcome

This application provides practical experience in web scraping, HTTP requests, HTML parsing, data extraction, pagination, file handling, and basic data analysis.
