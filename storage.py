import json
import os

FILE_PATH = "data/prices.json"

def load_data():
    if not os.path.exists(FILE_PATH):
        return []

    try:
        with open(FILE_PATH, "r", encoding="utf-8") as f:
            content = f.read().strip()
            if not content:
                return []
            return json.loads(content)

    except Exception as e:
        print("JSON broken or empty:", e)
        return []


def save_data(data):
    os.makedirs("data", exist_ok=True)

    with open(FILE_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    test = [{"title": "Test", "price": "£777.77"}]
    save_data(test)
    print("Storage check:")
    print(load_data())
