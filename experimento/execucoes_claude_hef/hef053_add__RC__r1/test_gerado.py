import pytest

from alvo import add


# R1: exemplos da docstring
def test_r1_docstring_example_2_3():
    assert add(2, 3) == 5


def test_r1_docstring_example_5_7():
    assert add(5, 7) == 12


# R1: caminhos e casos-limite da soma (não há if/else/laços; o único caminho é `return x + y`)
def test_r1_zero_plus_zero():
    assert add(0, 0) == 0


def test_r1_zero_left_operand():
    assert add(0, 9) == 9


def test_r1_zero_right_operand():
    assert add(9, 0) == 9


def test_r1_both_positive():
    assert add(10, 20) == 30


def test_r1_both_negative():
    assert add(-4, -6) == -10


def test_r1_positive_plus_negative_result_positive():
    assert add(10, -3) == 7


def test_r1_positive_plus_negative_result_negative():
    assert add(3, -10) == -7


def test_r1_negative_plus_positive_cancels_to_zero():
    assert add(-5, 5) == 0


def test_r1_commutativity():
    assert add(7, 13) == add(13, 7) == 20


def test_r1_large_integers():
    assert add(10**18, 10**18) == 2 * 10**18


def test_r1_result_beyond_32_bit_range():
    assert add(2**31 - 1, 1) == 2**31


def test_r1_negative_beyond_32_bit_range():
    assert add(-(2**31), -1) == -(2**31) - 1


# R1: entradas inválidas — o código não faz validação; o comportamento atual é o do operador `+` do Python
def test_r1_float_arguments_return_float():
    result = add(1.5, 2.25)
    assert result == 3.75
    assert isinstance(result, float)


def test_r1_mixed_int_and_float_returns_float():
    result = add(2, 0.5)
    assert result == 2.5
    assert isinstance(result, float)


def test_r1_string_arguments_concatenate():
    assert add("ab", "cd") == "abcd"


def test_r1_list_arguments_concatenate():
    assert add([1, 2], [3]) == [1, 2, 3]


def test_r1_int_plus_string_raises_type_error():
    with pytest.raises(TypeError):
        add(1, "2")


def test_r1_none_argument_raises_type_error():
    with pytest.raises(TypeError):
        add(None, 1)


def test_r1_missing_argument_raises_type_error():
    with pytest.raises(TypeError):
        add(1)


def test_r1_too_many_arguments_raises_type_error():
    with pytest.raises(TypeError):
        add(1, 2, 3)
