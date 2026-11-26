import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/catalogue/a-light-in-the-attic_1000/index.html"

response = requests.get(url, timeout=30)
response.raise_for_status()

soup = BeautifulSoup(response.text, "lxml")

availability = soup.select_one("p.instock.availability")

print("Availability:", availability.get_text(" ", strip=True))