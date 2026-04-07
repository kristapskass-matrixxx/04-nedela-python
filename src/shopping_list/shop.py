import sys
from shopping_list import storage, utils

def add_item(args):
    if len(args) < 2:
        print("Usage: add <name> <qty> [price]")
        return

    name = args[0]
    try:
        qty = int(args[1])
        if qty <= 0:
            raise ValueError
    except ValueError:
        print("Daudzumam jābūt pozitīvam skaitlim.")
        return

    if len(args) >= 3:
        try:
            price = float(args[2])
        except ValueError:
            print("Cena jāievada kā skaitlis.")
            return
    else:
        price = storage.get_price(name)
        if price is not None:
            ans = input(f"Atrasta cena: {price:.2f} EUR/gab. [A]kceptēt / [M]ainīt? > ").strip().upper()
            if ans == "M":
                while True:
                    try:
                        price = float(input("Jaunā cena: > ").strip())
                        if price <= 0:
                            raise ValueError
                        storage.set_price(name, price)
                        print(f"✓ Cena atjaunināta: {name} → {price:.2f} EUR")
                        break
                    except ValueError:
                        print("Derīga cena jāievada kā pozitīvs skaitlis.")
        else:
            while True:
                try:
                    price = float(input("Cena nav zināma. Ievadi cenu: > ").strip())
                    if price <= 0:
                        raise ValueError
                    storage.set_price(name, price)
                    print(f"✓ Cena saglabāta: {name} ({price:.2f} EUR)")
                    break
                except ValueError:
                    print("Derīga cena jāievada kā pozitīvs skaitlis.")

    items = storage.load_list()
    items.append({"name": name, "qty": qty, "price": price})
    storage.save_list(items)
    total = utils.calc_line_total({"qty": qty, "price": price})
    print(f"✓ Pievienots: {name} × {qty} ({price:.2f} EUR/gab.) = {total:.2f} EUR")

def list_items():
    items = storage.load_list()
    if not items:
        print("Iepirkumu saraksts ir tukšs.")
        return
    print("Iepirkumu saraksts:")
    for i, item in enumerate(items, 1):
        line_total = utils.calc_line_total(item)
        print(f"  {i}. {item['name']} × {item['qty']} — {item['price']:.2f} EUR/gab. — {line_total:.2f} EUR")

def total():
    items = storage.load_list()
    grand_total = utils.calc_grand_total(items)
    units = utils.count_units(items)
    print(f"Kopā: {grand_total:.2f} EUR ({units} vienības, {len(items)} produkti)")

def clear():
    storage.save_list([])
    print("✓ Iepirkumu saraksts izdzēsts.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Komandas: add, list, total, clear")
        sys.exit(1)

    cmd = sys.argv[1].lower()
    if cmd == "add":
        add_item(sys.argv[2:])
    elif cmd == "list":
        list_items()
    elif cmd == "total":
        total()
    elif cmd == "clear":
        clear()
    else:
        print("Nezināma komanda.")