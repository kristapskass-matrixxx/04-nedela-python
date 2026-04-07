import sys
from storage import load_list, save_list
from utils import calc_line_total, calc_grand_total, count_units

def add_item(name, qty_str, price_str):
    try:
        qty = int(qty_str)
        price = float(price_str)
        if qty <= 0 or price <= 0:
            raise ValueError
    except ValueError:
        print("Daudzumam un cenai jābūt pozitīviem skaitļiem!")
        return

    items = load_list()
    items.append({"name": name, "qty": qty, "price": price})
    save_list(items)
    total = calc_line_total({"name": name, "qty": qty, "price": price})
    print(f"✓ Pievienots: {name} × {qty} ({price:.2f} EUR/gab.) = {total:.2f} EUR")

def list_items():
    items = load_list()
    if not items:
        print("Iepirkumu saraksts ir tukšs.")
        return
    print("Iepirkumu saraksts:")
    for i, item in enumerate(items, start=1):
        line_total = calc_line_total(item)
        print(f"  {i}. {item['name']} × {item['qty']} — {item['price']:.2f} EUR/gab. — {line_total:.2f} EUR")

def total_items():
    items = load_list()
    if not items:
        print("Iepirkumu saraksts ir tukšs.")
        return
    grand_total = calc_grand_total(items)
    total_units = count_units(items)
    print(f"Kopā: {grand_total:.2f} EUR ({total_units} vienības, {len(items)} produkti)")

def clear_items():
    save_list([])
    print("Iepirkumu saraksts notīrīts.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Lūdzu, norādi komandu: add/list/total/clear")
        sys.exit(1)

    cmd = sys.argv[1].lower()

    if cmd == "add" and len(sys.argv) == 5:
        _, _, name, qty, price = sys.argv
        add_item(name, qty, price)
    elif cmd == "list":
        list_items()
    elif cmd == "total":
        total_items()
    elif cmd == "clear":
        clear_items()
    else:
        print("Nederīga komanda vai argumenti.")