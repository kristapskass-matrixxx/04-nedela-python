def calc_line_total(item):
    """Atgriež qty × price"""
    return round(item["qty"] * item["price"], 2)

def calc_grand_total(items):
    """Summē visus line totals"""
    return round(sum(calc_line_total(item) for item in items), 2)

def count_units(items):
    """Saskaita kopējo vienību skaitu"""
    return sum(item["qty"] for item in items)