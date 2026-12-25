import pytest

from target import (
    is_adult, celsius_to_fahrenheit, count_vowels, invert, greet,
    find_max, get_price, swap, common_items, is_leap_year, to_int,
    divide, power, square_root, factorial, average,
)


# 1. is_adult
@pytest.mark.parametrize("age, expected", [(0, False), (17, False), (18, True), (65, True)])
def test_is_adult_valid(age, expected):
    assert is_adult(age) is expected


def test_is_adult_negative():
    with pytest.raises(ValueError, match="age cannot be negative"):
        is_adult(-1)


def test_is_adult_wrong_type():
    with pytest.raises(TypeError):
        is_adult("18")


# 2. celsius_to_fahrenheit
@pytest.mark.parametrize("celsius, expected", [(0, 32.0), (100, 212.0), (-40, -40.0), (37, 98.6), (1.234, 34.22)])
def test_celsius_to_fahrenheit(celsius, expected):
    result = celsius_to_fahrenheit(celsius)
    assert isinstance(result, float)
    assert result == expected


def test_celsius_to_fahrenheit_wrong_type():
    with pytest.raises(TypeError):
        celsius_to_fahrenheit("hot")


# 3. count_vowels
@pytest.mark.parametrize("value, expected", [("", 0), ("rhythm", 0), ("AEIOU", 5), ("Hello World", 3), ("Education", 5)])
def test_count_vowels(value, expected):
    assert count_vowels(value) == expected


@pytest.mark.parametrize("value", [None, 123, True, ["a"]])
def test_count_vowels_wrong_type(value):
    with pytest.raises(TypeError, match="text must be a string"):
        count_vowels(value)


# 4. invert
@pytest.mark.parametrize("value, expected", [(True, False), (False, True)])
def test_invert(value, expected):
    assert invert(value) is expected


@pytest.mark.parametrize("value", [0, 1, "True", None, [], 1.0])
def test_invert_wrong_type(value):
    with pytest.raises(TypeError, match="flag must be True or False"):
        invert(value)


# 5. greet
@pytest.mark.parametrize("name", [None, "", "   ", "\t\n"])
def test_greet_guest(name):
    assert greet(name) == "Hello, Guest!"


@pytest.mark.parametrize("name, expected", [("Alice", "Hello, Alice!"), ("  Bob  ", "Hello, Bob!"), ("A B", "Hello, A B!")])
def test_greet_named(name, expected):
    assert greet(name) == expected


def test_greet_wrong_type_current_behavior():
    # The implementation calls .strip(); non-strings therefore raise AttributeError.
    with pytest.raises(AttributeError):
        greet(123)


# 6. find_max
@pytest.mark.parametrize("values, expected", [([1], 1), ([1, 9, 3], 9), ([-8, -2, -5], -2), ([2.5, 2.7], 2.7)])
def test_find_max(values, expected):
    assert find_max(values) == expected


def test_find_max_empty():
    with pytest.raises(ValueError, match="list is empty"):
        find_max([])


def test_find_max_incomparable_values():
    with pytest.raises(TypeError):
        find_max([1, "two"])


# 7. get_price

def test_get_price_existing_item():
    assert get_price({"apple": 10, "milk": 90}, "milk") == 90


def test_get_price_missing_item():
    with pytest.raises(KeyError, match="orange not found"):
        get_price({"apple": 10}, "orange")


def test_get_price_unhashable_key():
    with pytest.raises(TypeError):
        get_price({"apple": 10}, [])


# 8. swap
@pytest.mark.parametrize("pair, expected", [((1, 2), (2, 1)), (["a", "b"], ("b", "a")), ((None, 0), (0, None))])
def test_swap_valid(pair, expected):
    assert swap(pair) == expected
    assert isinstance(swap(pair), tuple)


@pytest.mark.parametrize("pair", [(), (1,), (1, 2, 3)])
def test_swap_wrong_length(pair):
    with pytest.raises(ValueError, match="pair must have exactly 2 values"):
        swap(pair)


# 9. common_items
@pytest.mark.parametrize("a, b, expected", [({1, 2}, {2, 3}, {2}), (set(), {1}, set()), ({"a"}, {"b"}, set())])
def test_common_items(a, b, expected):
    result = common_items(a, b)
    assert result == expected
    assert isinstance(result, set)


def test_common_items_wrong_type():
    with pytest.raises(TypeError):
        common_items({1, 2}, [2, 3])


# 10. is_leap_year
@pytest.mark.parametrize("year, expected", [(2024, True), (2023, False), (2000, True), (1900, False), (1, False), (400, True)])
def test_is_leap_year(year, expected):
    assert is_leap_year(year) is expected


def test_is_leap_year_zero():
    with pytest.raises(ValueError, match="year must be 1 or more"):
        is_leap_year(0)


def test_is_leap_year_wrong_type():
    with pytest.raises(TypeError):
        is_leap_year("2024")


# 11. to_int
@pytest.mark.parametrize("value, expected", [("12", 12), (12.9, 12), ("-7", -7), (0, 0), ("+5", 5)])
def test_to_int_valid(value, expected):
    result = to_int(value)
    assert result == expected
    assert isinstance(result, int)


@pytest.mark.parametrize("value", [True, False])
def test_to_int_rejects_bool(value):
    with pytest.raises(TypeError, match="bool is not allowed"):
        to_int(value)


def test_to_int_invalid_string():
    with pytest.raises(ValueError):
        to_int("12x")


def test_to_int_none():
    with pytest.raises(TypeError):
        to_int(None)


# 12. divide
@pytest.mark.parametrize("a, b, expected", [(10, 2, 5.0), (7, 2, 3.5), (-8, 2, -4.0), (0, 5, 0.0), (5, -2, -2.5)])
def test_divide_valid(a, b, expected):
    result = divide(a, b)
    assert result == expected
    assert isinstance(result, float)


@pytest.mark.parametrize("zero", [0, 0.0])
def test_divide_by_zero(zero):
    with pytest.raises(ZeroDivisionError, match="cannot divide by zero"):
        divide(10, zero)


def test_divide_wrong_type():
    with pytest.raises(TypeError):
        divide("10", 2)


# 13. power
@pytest.mark.parametrize("base, exponent, expected", [(2, 3, 8), (5, 0, 1), (2, -2, 0.25), (-2, 3, -8), (9, 0.5, 3.0)])
def test_power(base, exponent, expected):
    assert power(base, exponent) == pytest.approx(expected)


def test_power_wrong_type():
    with pytest.raises(TypeError):
        power("2", 3)


# 14. square_root
@pytest.mark.parametrize("value, expected", [(0, 0.0), (1, 1.0), (9, 3.0), (2, 2 ** 0.5)])
def test_square_root(value, expected):
    assert square_root(value) == pytest.approx(expected)


def test_square_root_negative():
    with pytest.raises(ValueError, match="cannot take the square root of a negative number"):
        square_root(-1)


def test_square_root_wrong_type():
    with pytest.raises(TypeError):
        square_root("9")


# 15. factorial
@pytest.mark.parametrize("value, expected", [(0, 1), (1, 1), (5, 120), (7, 5040)])
def test_factorial(value, expected):
    result = factorial(value)
    assert result == expected
    assert isinstance(result, int)


def test_factorial_negative():
    with pytest.raises(ValueError, match="factorial is not defined for negative numbers"):
        factorial(-1)


def test_factorial_non_integer():
    with pytest.raises(TypeError):
        factorial(3.5)


# 16. average
@pytest.mark.parametrize("values, expected", [([5], 5.0), ([1, 2, 3], 2.0), ([-2, 2], 0.0), ([1.5, 2.5], 2.0)])
def test_average(values, expected):
    result = average(values)
    assert result == expected
    assert isinstance(result, float)


def test_average_empty():
    with pytest.raises(ValueError, match="list is empty"):
        average([])


def test_average_non_numeric():
    with pytest.raises(TypeError):
        average([1, "two"])
