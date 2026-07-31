from cart import (
    add_item,
    remove_item,
    total,
    item_count,
    is_empty,
    apply_discount,
)


def test_add_item_adds_one_row():
    cart = add_item([], "apple", 0.50)
    assert cart == [{"name": "apple", "price": 0.50, "quantity": 1}]


def test_add_item_with_quantity():
    cart = add_item([], "apple", 0.50, 3)
    assert cart[0]["quantity"] == 3


def test_add_item_does_not_mutate_original():
    cart = []
    add_item(cart, "apple", 0.50)
    assert cart == []


def test_total_of_empty_cart_is_zero():
    assert total([]) == 0


def test_total_sums_price_times_quantity():
    cart = add_item(add_item([], "apple", 0.50, 2), "bread", 1.20)
    assert total(cart) == 2.20


def test_item_count_sums_quantities():
    cart = add_item(add_item([], "apple", 0.50, 2), "bread", 1.20, 3)
    assert item_count(cart) == 5


def test_remove_item_removes_matching():
    cart = add_item(add_item([], "apple", 0.50), "bread", 1.20)
    assert remove_item(cart, "apple") == [{"name": "bread", "price": 1.20, "quantity": 1}]


def test_remove_item_missing_leaves_cart_unchanged():
    cart = add_item([], "apple", 0.50)
    assert remove_item(cart, "milk") == cart


def test_is_empty_true_for_new_cart():
    assert is_empty([]) is True


def test_is_empty_false_after_add():
    assert is_empty(add_item([], "apple", 0.50)) is False


def test_apply_discount_takes_percent_off():
    assert apply_discount(100.0, 10) == 90.0


def test_apply_discount_zero_percent_unchanged():
    assert apply_discount(50.0, 0) == 50.0


def test_apply_discount_rounds_to_two_decimals():
    assert apply_discount(9.99, 15) == 8.49
