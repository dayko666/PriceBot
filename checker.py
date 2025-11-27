from storage import load_data, save_data

def normalize_price(price):
    
    return price.replace("£", "").replace(",", "").strip()


def check_price(new_data):
    old_data = load_data()

    if not old_data:
        save_data([new_data])
        print("First save of price")
        return

    last_price = old_data[-1]["price"]

    if normalize_price(new_data["price"]) != normalize_price(last_price):
        print("Price changed!")
        print("Was:", last_price)
        print("Now:", new_data["price"])
    else:
        print("Price not changed")

    old_data.append(new_data)
    save_data(old_data)


if __name__ == "__main__":
    test_data = {"title": "Pikachu", "price": "£100.00"}
    check_price(test_data)
