import requests
from bs4 import BeautifulSoup

url = "https://books.toscrape.com/"

response = requests.get(url, timeout=30)

print(f"Status Code: {response.status_code}")

soup = BeautifulSoup(response.text, 'lxml')

products = soup.select("article.product_pod")

print(f"Total Products: {len(products)}")

for product in products:

    name = product.select_one("h3 a")["title"]
    price = product.select_one(".price_color").text.strip()
    availability = product.select_one(".availability").text.strip()
    rating = product.select_one(".star-rating")["class"][1]
    product_url = product.select_one("h3 a")["href"]

    print({
        "product name: " : name,
        "price: ": price,
        "availability: " : availability,
        "rating: " : rating,
        "product_url: " : product_url
    })
