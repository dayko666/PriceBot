import requests
from bs4 import BeautifulSoup
from config import URL, HEADERS
import urllib3

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def get_product_data():
    try:
        r = requests.get(URL, headers=HEADERS, timeout=10, verify=False)
        soup = BeautifulSoup(r.text, "html.parser")

        title = soup.find("h1").text.strip()

        price_block = soup.find("p", class_="price")
        price = price_block.find("span").text.strip()

        return {
            "title": title,
            "price": price
        }

    except Exception as e:
        print("Parser error:", e)
        return None


if __name__ == "__main__":
    print("Parser check:")
    print(get_product_data())
