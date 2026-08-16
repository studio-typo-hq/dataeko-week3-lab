from orders import is_large, total_sugar, discount


def test_is_large():
    assert is_large({"size": "large"}) is True
    assert is_large({"size": "small"}) is False


def test_total_sugar():
    assert total_sugar([{"sugar": 2}, {"sugar": 3}]) == 5


def test_total_sugar_empty():
    assert total_sugar([]) == 0


def test_discount():
    assert discount({"size": "large", "price": 100}) == 90
    assert discount({"size": "small", "price": 100}) == 100
