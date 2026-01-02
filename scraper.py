import requests
from bs4 import BeautifulSoup

print("Script started")  # DEBUG LINE

URL = "https://books.toscrape.com/"

response = requests.get(URL)
print("Status code:", response.status_code)

soup = BeautifulSoup(response.text, "html.parser")

books = soup.find_all("article", class_="product_pod")
print("Books found:", len(books))

for book in books:
    title = book.h3.a["title"]
    price = book.find("p", class_="price_color").text
    availability = book.find("p", class_="instock availability").text.strip()

    print(title, price, availability)
