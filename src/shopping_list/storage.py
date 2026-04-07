import json
import os

SHOPPING_FILE = "src/shopping_list/shopping.json"
PRICES_FILE = "src/shopping_list/prices.json"

# ----- Shopping list -----
def load_list():
    if not os.path.exists(SHOPPING_FILE):
        return []
    with open(SHOPPING_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_list(items):
    with open(SHOPPING_FILE, "w", encoding="utf-8") as f:
        json.dump(items, f, indent=2, ensure_ascii=False)

# ----- Price database -----
def load_prices():
    if not os.path.exists(PRICES_FILE):
        return {}
    with open(PRICES_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_prices(prices):
    with open(PRICES_FILE, "w", encoding="utf-8") as f:
        json.dump(prices, f, indent=2, ensure_ascii=False)

def get_price(name):
    prices = load_prices()
    return prices.get(name)

def set_price(name, price):
    prices = load_prices()
    prices[name] = price
    save_prices(prices)