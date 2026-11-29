import pytest
from alvo import sum_product


# R1 — Comportamento descrito na docstring


def test_r1_empty_list_returns_zero_sum_and_one_product():
    # Caso da docstring: lista vazia -> soma 0, produto 1 (elementos neutros)
    assert sum_product([]) == (0, 1)


def test_r1_docstring_example_1_2_3_4():
    # Caso da docstring: [1, 2, 3, 4] -> (10, 24)
    assert sum_product([1, 2, 3, 4]) == (10, 24)


def test_r1_returns_tuple_type():
    result = sum_product([1, 2])
    assert isinstance(result, tuple)
    assert len(result) == 2


def test_r1_returns_ints():
    s, p = sum_product([1, 2, 3])
    assert isinstance(s, int)
    assert isinstance(p, int)


def test_r1_single_element_positive():
    # Um único elemento: soma e produto são o próprio elemento
    assert sum_product([5]) == (5, 5)


def test_r1_single_element_zero():
    assert sum_product([0]) == (0, 0)


def test_r1_single_element_negative():
    assert sum_product([-7]) == (-7, -7)


def test_r1_two_elements():
    assert sum_product([2, 3]) == (5, 6)


def test_r1_all_positive_numbers():
    assert sum_product([1, 2, 3, 4, 5]) == (15, 120)


def test_r1_all_negative_numbers():
    # Soma de negativos é negativa; produto de quantidade par é positivo
    assert sum_product([-1, -2, -3]) == (-6, -6)
    assert sum_product([-1, -2]) == (-3, 2)


def test_r1_mixed_positive_and_negative():
    assert sum_product([-1, 2, -3, 4]) == (2, 24)


def test_r1_contains_zero_product_is_zero():
    # Um zero na lista zera o produto, mas a soma ignora o zero
    assert sum_product([3, 0, 4]) == (7, 0)


def test_r1_all_zeros():
    assert sum_product([0, 0, 0]) == (0, 0)


def test_r1_list_with_one_and_produce_identity():
    # 1 é neutro para o produto
    assert sum_product([1, 1, 1]) == (3, 1)


def test_r1_sum_cancels_to_zero():
    # Soma pode ser zero sem que a lista seja vazia
    assert sum_product([5, -5]) == (0, -25)


def test_r1_product_overflow_like_large_values_python_int():
    # Inteiros Python não estouram; valores grandes são exatos
    big = 10**20
    assert sum_product([big, big]) == (2 * big, big * big)


def test_r1_does_not_modify_input_list():
    numbers = [1, 2, 3]
    sum_product(numbers)
    assert numbers == [1, 2, 3]


def test_r1_order_independent_result():
    assert sum_product([1, 2, 3, 4]) == sum_product([4, 3, 2, 1])


def test_r1_long_list():
    numbers = list(range(1, 11))  # 1..10
    assert sum_product(numbers) == (55, 3628800)


# Valores-limite e casos de fronteira do laço (for n in numbers)


def test_r1_loop_boundary_zero_iterations():
    # Laço não executa: retorna valores iniciais
    assert sum_product([]) == (0, 1)


def test_r1_loop_boundary_one_iteration():
    assert sum_product([9]) == (9, 9)


def test_r1_loop_boundary_two_iterations():
    assert sum_product([9, 2]) == (11, 18)


def test_r1_loop_zero_first_then_nonzero():
    assert sum_product([0, 7]) == (7, 0)


def test_r1_loop_zero_last_then_nonzero():
    assert sum_product([7, 0]) == (7, 0)


# Entradas inválidas: o código atual não valida tipos, então o comportamento
# observado é fixado (erro de tipo ao somar/multiplicar valores não numéricos).


def test_r1_none_input_raises_type_error():
    with pytest.raises(TypeError):
        sum_product(None)


def test_r1_non_iterable_input_raises_type_error():
    with pytest.raises(TypeError):
        sum_product(5)


def test_r1_string_elements_raise_type_error():
    # sum_value (int) += "a" -> TypeError
    with pytest.raises(TypeError):
        sum_product(["a", "b"])


def test_r1_float_elements_are_accepted_and_return_float_values():
    # Sem validação de tipo: floats passam e o resultado é numérico
    s, p = sum_product([1.5, 2.0])
    assert s == pytest.approx(3.5)
    assert p == pytest.approx(3.0)


def test_r1_none_element_raises_type_error():
    with pytest.raises(TypeError):
        sum_product([1, None, 3])
