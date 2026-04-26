# Interactive Web Scraper Explorer 🕸️

**Author:** Samarth Dasare  
**Project:** Cognifyz Task 6  

## Objective
Fetch data from a website and present it in a user-friendly way using Python web scraping libraries.

## Overview
This project presents an interactive web application built with **Streamlit**. It solves the common problem of running complex command-line scripts by providing a beautiful, intuitive UI to scrape and visualize data from almost any website. 

It aims to go above and beyond the requirements to serve as a strong portfolio entry, demonstrating modern UI/UX practices coupled with backend web scraping techniques.

## Features
- **Pre-built Templates:** Instantly extract data from popular practice sites (e.g., *Quotes to Scrape*, *Books to Scrape*).
- **Custom Scraper:** Input any URL and supply a CSS selector to dynamically extract specific web text. This satisfies the requirement to "Test the program with different websites".
- **User-Friendly Presentation:** Data is immediately presented in tabular format rather than pure terminal output.
- **Export Options:** Download results locally as a fast, clean CSV.
- **Aesthetic UI:** Designed carefully to look extremely professional and polished.

## Technologies Used
- `Python`
- `Streamlit` (for the interactive frontend presentation)
- `BeautifulSoup4` (for HTML parsing)
- `Requests` (for fetching data safely)
- `Pandas` (for data structuring)

## How to Run

1. Make sure you have Python installed.
2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application using Streamlit:
   ```bash
   streamlit run app.py
   ```
4. Open the provided localhost URL in your browser to interact with the GUI.

## Testing with Different Websites
The app allows you to toggle to "Custom Scraper Mode" on the left sidebar.
Here, you can input a link to any website (e.g., `https://example.com`) and target elements via their HTML CSS selectors (e.g., targeting paragraph tags with `p` or specific headings like `h1`). The app immediately fetches and structures your custom scraped data.
