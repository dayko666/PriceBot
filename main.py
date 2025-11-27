from parser import get_product_data
from checker import check_price

def main():
    print("Start monitoring...")

    data = get_product_data()

    if data:
        check_price(data)
    else:
        print("No data received")


if __name__ == "__main__":
    main()
