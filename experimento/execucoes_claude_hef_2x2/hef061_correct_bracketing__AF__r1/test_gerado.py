import pytest

from alvo import correct_bracketing


# R1 — Exemplos da docstring


def test_r1_single_open_bracket_is_false():
    assert correct_bracketing("(") is False


def test_r1_simple_pair_is_true():
    assert correct_bracketing("()") is True


def test_r1_nested_pairs_is_true():
    assert correct_bracketing("(()())") is True


def test_r1_closing_before_opening_is_false():
    assert correct_bracketing(")(()") is False


# R1 — Valores-limite e casos relacionados a "cada abertura tem fechamento"


def test_r1_single_closing_bracket_is_false():
    assert correct_bracketing(")") is False


def test_r1_multiple_open_brackets_without_closing_is_false():
    assert correct_bracketing("(((") is False


def test_r1_more_closing_than_opening_is_false():
    assert correct_bracketing("())") is False


def test_r1_extra_opening_at_end_is_false():
    assert correct_bracketing("()(") is False


def test_r1_sequential_pairs_is_true():
    assert correct_bracketing("()()()") is True


def test_r1_deeply_nested_is_true():
    assert correct_bracketing("((((()))))") is True


def test_r1_deeply_nested_missing_one_closing_is_false():
    assert correct_bracketing("((((())))") is False


def test_r1_closing_first_with_balanced_count_is_false():
    assert correct_bracketing(")()(") is False


@pytest.mark.parametrize(
    "brackets, expected",
    [
        ("(", False),
        ("()", True),
        ("(()())", True),
        (")(()", False),
        (")", False),
        ("(((", False),
        ("())", False),
        ("()(", False),
    ],
)
def test_r1_parametrized_docstring_and_boundary_cases(brackets, expected):
    assert correct_bracketing(brackets) is expected
