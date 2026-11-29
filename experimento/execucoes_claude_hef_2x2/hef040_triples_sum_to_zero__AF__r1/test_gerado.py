import pytest

from alvo import triples_sum_to_zero


# R1 — Exemplos da docstring


def test_r1_docstring_example_no_zero_triple():
    # [1, 3, 5, 0]: nenhuma terna distinta soma zero
    assert triples_sum_to_zero([1, 3, 5, 0]) is False


def test_r1_docstring_example_with_zero_triple():
    # [1, 3, -2, 1]: 1 + (-2) + 1 = 0 (elementos em posições distintas)
    assert triples_sum_to_zero([1, 3, -2, 1]) is True


def test_r1_docstring_example_all_positive():
    # [1, 2, 3, 7]: todos positivos, nenhuma terna soma zero
    assert triples_sum_to_zero([1, 2, 3, 7]) is False


def test_r1_docstring_example_multiple_values():
    # [2, 4, -5, 3, 9, 7]: 2 + 3 + (-5) = 0
    assert triples_sum_to_zero([2, 4, -5, 3, 9, 7]) is True


def test_r1_docstring_example_single_element():
    # [1]: menos de três elementos
    assert triples_sum_to_zero([1]) is False


# R1 — Casos derivados da regra: "três elementos distintos" (posições distintas)


def test_r1_triple_requires_three_elements():
    # Com apenas dois elementos não há terna possível
    assert triples_sum_to_zero([0, 0]) is False


def test_r1_three_elements_summing_to_zero():
    assert triples_sum_to_zero([3, -1, -2]) is True


def test_r1_three_elements_not_summing_to_zero():
    assert triples_sum_to_zero([3, 1, 2]) is False


def test_r1_zero_triple_of_zeros_in_distinct_positions():
    # Três zeros em posições distintas somam zero
    assert triples_sum_to_zero([0, 0, 0]) is True


def test_r1_two_zeros_are_not_three_distinct_elements():
    # Apenas duas posições com zero: não é terna de elementos distintos
    assert triples_sum_to_zero([0, 0, 5]) is False


def test_r1_same_value_not_reused_as_distinct_element():
    # 5 aparece uma vez; 5 + 5 + (-10) exigiria reutilizar o mesmo elemento
    assert triples_sum_to_zero([5, -10, 1]) is False


def test_r1_duplicate_values_in_distinct_positions_allowed():
    # Valores repetidos em posições diferentes podem formar a terna
    assert triples_sum_to_zero([4, 4, -8]) is True


def test_r1_negative_only_list():
    assert triples_sum_to_zero([-1, -2, -3]) is False


def test_r1_mixed_signs_no_zero_triple():
    assert triples_sum_to_zero([-5, 1, 2, 10]) is False


def test_r1_zero_triple_found_among_many_elements():
    assert triples_sum_to_zero([10, 20, -7, 30, -23, 1]) is True


# R1 — Entrada vazia (fronteira)


def test_r1_empty_list_returns_false():
    assert triples_sum_to_zero([]) is False
