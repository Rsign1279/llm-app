import requests
from bs4 import BeautifulSoup
import csv

# Target URL (page 1 of the bookstore)
BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"

# Prepare CSV file
with open("books_data.csv", mode="w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Title", "Price", "Rating", "Product Link"])

    # Loop through first 5 pages for demo
    for page in range(1, 6):
        print(f"Scraping page {page}...")
        url = BASE_URL.format(page)
        response = requests.get(url)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        books = soup.find_all("article", class_="product_pod")

        for book in books:
            title = book.h3.a["title"]
            price = book.find("p", class_="price_color").text.strip()
            rating = book.p["class"][1]  # The second class is the star rating
            relative_link = book.h3.a["href"]
            product_link = "https://books.toscrape.com/catalogue/" + relative_link

            writer.writerow([title, price, rating, product_link])

print("✅ Scraping complete! Data saved to 'books_data.csv'")
# import pandas as pd

# # Replace with the URL of the webpage containing the table you want to scrape
# url = "https://stockx.com"

# try:
#     # Read HTML tables from the URL into a list of DataFrames
#     # The [0] selects the first table found on the page
#     df_list = pd.read_html(url)

#     # Assuming the desired table is the first one found
#     df = df_list[0]

#     print("Successfully scraped the table:")
#     print(df.head())

# except Exception as e:
#     print(f"An error occurred during web scraping: {e}")
# import pandas as pd

# # URL of the webpage containing tables
# url = 'https://en.wikipedia.org/wiki/List_of_countries_by_GDP_(nominal)'

# try:
#     # Read tables from the URL into a list of DataFrames
#     # The [0] selects the first table found on the page.
#     # You might need to inspect the webpage to determine which index corresponds to the desired table.
#     gdp_tables = pd.read_html(url)

#     # Assuming the table of interest is the first one (index 0)
#     df_gdp = gdp_tables[0]

#     print("Successfully scraped the table:")
#     print(df_gdp.head()) # Display the first few rows of the DataFrame

# except Exception as e:
#     print(f"An error occurred during web scraping: {e}")
# import pandas as pd
# import requests
# from bs4 import BeautifulSoup

# # Define the URL of the webpage to scrape
# url = 'https://www.basketball-reference.com/leagues/NBA_2020_totals.html'

# # Send an HTTP GET request to the URL
# response = requests.get(url)

# # Parse the HTML content of the page using BeautifulSoup
# soup = BeautifulSoup(response.content, 'html.parser')

# # Find the HTML table containing the data
# # In this example, we're looking for a table with a specific name or ID.
# # You might need to inspect the webpage's HTML to find the correct identifier.
# table = soup.find(name='table') # Assuming there's only one table or the first one is the target

# # Use pandas' read_html to directly read the HTML table into a DataFrame
# # read_html returns a list of DataFrames, so we select the first one (index 0)
# df = pd.read_html(str(table))[0]

# # Optional: Set a meaningful index, if applicable
# if 'Rk' in df.columns:
#     df = df.set_index('Rk')

# # Display the first few rows of the DataFrame
# print(df.head())