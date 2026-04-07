import json
import os

SHOPPING_FILE = "shopping.json"

def load_list():
    """Nolasa iepirkumu sarakstu no JSON faila. Ja fails neeksistē, atgriež []"""
    if not os.path.exists(SHOPPING_FILE):
        return []
    with open(SHOPPING_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def save_list(items):
    """Saglabā iepirkumu sarakstu JSON failā"""
    with open(SHOPPING_FILE, "w", encoding="utf-8") as f:
        json.dump(items, f, indent=2, ensure_ascii=False)