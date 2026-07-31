def add_item(cart, name, price, quantity=1):
    return cart + [{"name": name, "price": price, "quantity": quantity}]


def remove_item(cart, name):
    return [item for item in cart if item["name"] != name]


def total(cart):
    return sum(item["price"] * item["quantity"] for item in cart)


def item_count(cart):
    return sum(item["quantity"] for item in cart)


def is_empty(cart):
    return len(cart) == 0


def apply_discount(amount, percent):
    return round(amount * (1 - percent / 100), 2)
