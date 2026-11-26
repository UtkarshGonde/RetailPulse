import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin
import time
import pandas as pd
import re
from pathlib import Path



base_url = "https://books.toscrape.com/"

current_url = base_url

all_products = []

checkpoint_path = Path("data/processed/product_details_checkpoint.csv")

if checkpoint_path.exists():

    checkpoint_df = pd.read_csv(checkpoint_path)

    all_products = checkpoint_df.to_dict("records")

    completed_urls = set(
        checkpoint_df.loc[
            checkpoint_df["availability_status"] != "Unknown",
            "product_url"
        ]
    )

    print("Previously completed products:", len(completed_urls))

else:

    completed_urls = set()

    print("Starting a fresh scraping session.")
    
products_by_url = {
    record["product_url"]: record
    for record in all_products
}

failed_product_urls = []

def get_product_details(product_url):

    for attempt in range(1, 4):

        try:
            response = requests.get(product_url, timeout=(10, 30))
            response.raise_for_status()
            break

        except requests.exceptions.RequestException as error:

            print(f"Request failed: {product_url}")
            print(f"Attempt {attempt}/3: {error}")

            if attempt == 3:
                failed_product_urls.append(product_url)

                return {
                    "availability_status": "Unknown",
                    "stock_quantity": None
                }

            time.sleep(attempt * 2)

    time.sleep(1)

    soup = BeautifulSoup(response.text, "lxml")

    availability_element = soup.select_one("p.availability")

    if availability_element is None:

        failed_product_urls.append(product_url)

        return {
            "availability_status": "Unknown",
            "stock_quantity": None
        }

    availability_text = availability_element.get_text(" ", strip=True)

    quantity_match = re.search(r"\((\d+) available\)", availability_text)

    stock_quantity = int(quantity_match.group(1)) if quantity_match else None

    return {
    "availability_status": (
        "In Stock" if "In stock" in availability_text
        else "Out of Stock" if "Out of stock" in availability_text
        else "Unknown"
    ),
    "stock_quantity": stock_quantity
}
while current_url:

    print(f"Scraping : {current_url}")

    response = requests.get(current_url,timeout=30)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, 'lxml')

    products = soup.select("article.product_pod")

    print(f"Products found: {len(products)}")

    for product in products:

        product_url = urljoin(
            current_url,
            product.select_one("h3 a")["href"]
        )

        if product_url in completed_urls:
            print(f"Skipping completed product: {product_url}")
            continue

        name = product.select_one("h3 a")["title"]

        price = product.select_one(".price_color").text.strip()

        # availability = product.select_one(".availability").text.strip()

        rating = product.select_one(".star-rating")["class"][1]

        details = get_product_details(product_url)


        products_by_url[product_url] = {
                        "product_name": name,
                        "product_price": price,
                        "availability_status": details["availability_status"],
                        "stock_quantity": details["stock_quantity"],
                        "rating": rating,
                        "product_url": product_url
                    }

        checkpoint_df = pd.DataFrame(products_by_url.values())
        checkpoint_df.to_csv(checkpoint_path, index=False)

        if details["availability_status"] != "Unknown":
            completed_urls.add(product_url)

        print(
                f"Processed: {len(products_by_url)}/1000 | "
                f"Product: {name}"
            )

    next_button = soup.select_one("li.next a")

    if next_button:
        next_page = next_button["href"]
        current_url = urljoin(current_url, next_page)
    else:
        current_url = None

    time.sleep(1)

print(f"\nTotal products Collected: {len(products_by_url)}")

df = pd.DataFrame(products_by_url.values())

df.to_csv("data/raw/books_catalog.csv", index=False)

print("\nCSV file saved successfully!")
print("Dataset shape:", df.shape)

failed_df = df[df["availability_status"] == "Unknown"]

failed_df[["product_url"]].to_csv(
    "data/rejected/failed_product_urls.csv",
    index=False
)

print("Failed product URLs:", len(failed_df))