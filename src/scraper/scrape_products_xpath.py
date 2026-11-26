import requests
from lxml import html

url = "https://books.toscrape.com/"

response = requests.get(url,timeout=30)

print(f"Status Code: {response.status_code}")

tree = html.fromstring(response.content)

products = tree.xpath("//article[contains(@class , 'product_pod')]")

print(f"Total Products: {len(products)}")

for product in products:

    name = product.xpath(".//h3/a/@title")[0]
    price = product.xpath(".//p[contains(@class,'price_color')]/text()")[0].strip()
    availability = " ".join(product.xpath(".//p[contains(@class, 'availability')]//text()")).strip()
    rating = product.xpath(".//p[contains(@class, 'star-rating')]/@class")[0].split()[-1]
    product_url = product.xpath(".//h3/a/@href")[0]

    print({
            "product name: " : name,
            "price: ": price,
            "availability: " : availability,
            "rating: " : rating,
            "product_url: " : product_url
        })