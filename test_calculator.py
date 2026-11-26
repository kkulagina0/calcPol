import pytest

from calculator import calculate, split_expression, to_rpn


def test_tokenization():
    assert split_expression("2 + 3 * 4") == [
        "2", "+", "3", "*", "4"
    ]
    assert split_expression("1.5 + 2.25") == [
        "1.5", "+", "2.25"
    ]
    assert split_expression("(2 + 3) * 4") == [
        "(", "2", "+", "3", ")", "*", "4"
    ]
    assert split_expression("-5 + 3") == [
        "-", "5", "+", "3"
    ]

def test_tokenization_spaces():
    assert split_expression("  10  *\n  2  ") == [
        "10", "*", "2"
    ]

def test_tokenization_errors():
    wrong = ["3..5", ".", "2 & 3", "abc", "5 @ 2"]

    for expression in wrong:
        with pytest.raises(ValueError):
            split_expression(expression)

def test_rpn():
    assert to_rpn("2 + 3 * 4") == ["2", "3", "4", "*", "+"]
    assert to_rpn("(2 + 3) * 4") == ["2", "3", "+", "4", "*"]


def test_operations():
    assert calculate("2 + 3") == 5
    assert calculate("10 - 4") == 6
    assert calculate("3 * 5") == 15
    assert calculate("10 / 4") == 2.5
    assert calculate("2 ^ 3") == 8


def test_brackets_and_priority():
    assert calculate("2 + 3 * 4") == 14
    assert calculate("(2 + 3) * 4") == 20
    assert calculate("2 ^ 3 ^ 2") == 512


def test_negative_numbers():
    assert calculate("-2 ^ 2") == -4
    assert calculate("(-2) ^ 2") == 4
    assert calculate("2 ^ -2") == 0.25
    assert calculate("3 * -(2 + 1)") == -9


def test_decimal_numbers():
    assert calculate("1.5 + .5") == 2


def test_errors():
    wrong = [
        "",
        "2 +",
        "(2 + 3",
        "2 + 3)",
        "2 ** 3",
        "2 3",
        "2(3)",
        "3..5",
        "abc",
        "()",
    ]
    for expression in wrong:
        with pytest.raises(ValueError):
            calculate(expression)


def test_zero_division():
    with pytest.raises(ZeroDivisionError):
        calculate("1 / (2 - 2)")
