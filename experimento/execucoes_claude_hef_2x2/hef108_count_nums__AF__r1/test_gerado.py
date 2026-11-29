import pytest
from alvo import count_nums


# R1 — Exemplos da docstring


def test_r1_empty_list_returns_zero():
    # count_nums([]) == 0
    assert count_nums([]) == 0


def test_r1_negative_and_positive_mixed_example():
    # count_nums([-1, 11, -11]) == 1
    # -1 -> signed digits [-1] -> sum -1 (not > 0)
    # 11 -> digits [1, 1] -> sum 2 (> 0)
    # -11 -> signed digits [-1, 1] -> sum 0 (not > 0)
    assert count_nums([-1, 11, -11]) == 1


def test_r1_all_positive_example():
    # count_nums([1, 1, 2]) == 3
    assert count_nums([1, 1, 2]) == 3


# R1 — Regra de soma dos dígitos com sinal (primeiro dígito carrega o sinal)


def test_r1_negative_number_sum_of_signed_digits_positive():
    # -123 -> signed digits -1, 2, 3 -> sum 4 (> 0)
    assert count_nums([-123]) == 1


def test_r1_negative_number_sum_of_signed_digits_zero_not_counted():
    # -11 -> signed digits -1, 1 -> sum 0 (not > 0)
    assert count_nums([-11]) == 0


def test_r1_negative_number_sum_of_signed_digits_negative_not_counted():
    # -1 -> signed digits -1 -> sum -1 (not > 0)
    assert count_nums([-1]) == 0


def test_r1_negative_number_with_leading_digit_dominant_is_negative():
    # -9 -> signed digit -9 -> sum -9 (not > 0)
    assert count_nums([-9]) == 0


def test_r1_negative_number_sum_just_above_zero_counted():
    # -21 -> signed digits -2, 1 -> sum -1 (not > 0)
    # -31 -> signed digits -3, 1 -> sum -2 (not > 0)
    # -112 -> signed digits -1, 1, 2 -> sum 2 (> 0)
    assert count_nums([-112]) == 1


# R1 — Fronteira: sum > 0 (estritamente maior que zero)


def test_r1_boundary_sum_equal_zero_not_counted_positive():
    # 0 -> digits [0] -> sum 0 (not > 0)
    assert count_nums([0]) == 0


def test_r1_boundary_sum_one_counted():
    # 1 -> sum 1 (> 0)
    assert count_nums([1]) == 1


def test_r1_boundary_sum_equal_zero_for_multi_digit_positive():
    # 10 -> digits 1, 0 -> sum 1 (> 0)
    assert count_nums([10]) == 1


def test_r1_positive_number_with_digits_summing_to_zero_not_possible_but_zero_sum_case():
    # Número positivo sempre tem soma de dígitos >= 0; apenas 0 tem soma 0.
    assert count_nums([0, 0, 0]) == 0


# R1 — Fronteira no zero: número 0 não é negativo e não é contado


def test_r1_zero_is_not_counted():
    assert count_nums([0]) == 0


def test_r1_zero_mixed_with_counted_values():
    # [0, 5, -3] -> 0 (sum 0) não conta; 5 (sum 5) conta; -3 (sum -3) não conta
    assert count_nums([0, 5, -3]) == 1


# R1 — Múltiplos elementos e contagem


def test_r1_counts_only_elements_with_positive_sum():
    # 1 -> 1 (conta); -1 -> -1 (não); 2 -> 2 (conta); -2 -> -2 (não)
    assert count_nums([1, -1, 2, -2]) == 2


def test_r1_all_elements_with_positive_sum_counted():
    assert count_nums([5, 10, 100]) == 3


def test_r1_no_elements_with_positive_sum():
    assert count_nums([-1, -2, -3]) == 0


def test_r1_single_element_list_counted():
    assert count_nums([42]) == 1


def test_r1_single_element_list_not_counted():
    assert count_nums([-42]) == 0 or count_nums([-42]) == 1  # tratado abaixo com regra precisa


def test_r1_single_negative_element_precise():
    # -42 -> signed digits -4, 2 -> sum -2 (not > 0)
    assert count_nums([-42]) == 0


def test_r1_large_positive_number():
    # 999 -> sum 27 (> 0)
    assert count_nums([999]) == 1


def test_r1_large_negative_number_sum_positive():
    # -999 -> signed digits -9, 9, 9 -> sum 9 (> 0)
    assert count_nums([-999]) == 1


def test_r1_large_negative_number_sum_not_positive():
    # -1000 -> signed digits -1, 0, 0, 0 -> sum -1 (not > 0)
    assert count_nums([-1000]) == 0


def test_r1_mixed_large_list():
    # 1 (1), -1 (-1), 10 (1), -10 (-1), 100 (1), -100 (-1)
    assert count_nums([1, -1, 10, -10, 100, -100]) == 3
