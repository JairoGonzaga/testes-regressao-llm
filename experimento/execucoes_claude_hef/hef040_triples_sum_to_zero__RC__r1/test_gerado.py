import pytest
from alvo import triples_sum_to_zero


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (comportamento canônico)
# ---------------------------------------------------------------------------

def test_r1_docstring_example_1_returns_false():
    assert triples_sum_to_zero([1, 3, 5, 0]) is False


def test_r1_docstring_example_2_returns_true():
    assert triples_sum_to_zero([1, 3, -2, 1]) is True


def test_r1_docstring_example_3_returns_false():
    assert triples_sum_to_zero([1, 2, 3, 7]) is False


def test_r1_docstring_example_4_returns_true():
    assert triples_sum_to_zero([2, 4, -5, 3, 9, 7]) is True


def test_r1_docstring_example_5_single_element_returns_false():
    assert triples_sum_to_zero([1]) is False


# ---------------------------------------------------------------------------
# R1 — Caminhos do laço triplo aninhado (i < j < k)
# ---------------------------------------------------------------------------

def test_r1_empty_list_returns_false():
    # Laços não executam; retorno final False.
    assert triples_sum_to_zero([]) is False


def test_r1_two_elements_returns_false():
    # len < 3: k-laço nunca executa.
    assert triples_sum_to_zero([0, 0]) is False


def test_r1_two_elements_summing_zero_returns_false():
    assert triples_sum_to_zero([3, -3]) is False


def test_r1_exactly_three_elements_sum_zero_returns_true():
    # Menor entrada possível que retorna True.
    assert triples_sum_to_zero([1, 2, -3]) is True


def test_r1_exactly_three_elements_not_sum_zero_returns_false():
    assert triples_sum_to_zero([1, 2, 3]) is False


def test_r1_three_zeros_returns_true():
    # Zeros são elementos distintos por posição; soma 0.
    assert triples_sum_to_zero([0, 0, 0]) is True


def test_r1_two_zeros_and_nonzero_returns_false():
    assert triples_sum_to_zero([0, 0, 1]) is False


def test_r1_triple_at_start_returns_true():
    assert triples_sum_to_zero([-1, -2, 3, 10, 20]) is True


def test_r1_triple_at_end_returns_true():
    assert triples_sum_to_zero([10, 20, 30, -1, -2, 3]) is True


def test_r1_triple_in_middle_returns_true():
    assert triples_sum_to_zero([5, 7, -4, -1, 5, 9]) is True


def test_r1_zero_sum_pair_without_third_returns_false():
    # Pares que somam zero não bastam; é preciso um terceiro elemento.
    assert triples_sum_to_zero([4, -4, 1, 2]) is False


def test_r1_same_value_repeated_sums_zero_returns_false():
    # [1,1,1] soma 3; [1,1,-2] soma 0 e deve ser True.
    assert triples_sum_to_zero([1, 1, 1]) is False


def test_r1_repeated_values_forming_zero_sum_returns_true():
    assert triples_sum_to_zero([1, 1, -2]) is True


def test_r1_all_positive_returns_false():
    assert triples_sum_to_zero([1, 2, 3, 4, 5, 6]) is False


def test_r1_all_negative_returns_false():
    assert triples_sum_to_zero([-1, -2, -3, -4, -5]) is False


def test_r1_large_values_sum_zero_returns_true():
    assert triples_sum_to_zero([10**9, -10**9, 0, 7]) is True


def test_r1_large_values_not_sum_zero_returns_false():
    assert triples_sum_to_zero([10**9, 10**9, -10**9]) is False


def test_r1_only_first_three_form_zero_returns_true():
    assert triples_sum_to_zero([1, 2, -3, 100, 200]) is True


def test_r1_zero_sum_triple_found_after_non_matching_triples_returns_true():
    # Varre vários triplos antes de encontrar o correto.
    assert triples_sum_to_zero([1, 2, 4, 8, -12]) is True


def test_r1_near_miss_off_by_one_returns_false():
    # Soma 1 para o único triplo possível.
    assert triples_sum_to_zero([1, 2, -2]) is False


def test_r1_near_miss_off_by_minus_one_returns_false():
    assert triples_sum_to_zero([1, 2, -4]) is False


def test_r1_negative_triple_sum_zero_is_impossible_returns_false():
    assert triples_sum_to_zero([-1, -1, -1]) is False




def test_r1_single_zero_element_returns_false():
    assert triples_sum_to_zero([0]) is False


# ---------------------------------------------------------------------------
# R1 — Tipos de entrada não tratados explicitamente
# ---------------------------------------------------------------------------

def test_r1_none_input_raises_type_error():
    # len(None) levanta TypeError; o código não trata None.
    with pytest.raises(TypeError):
        triples_sum_to_zero(None)


def test_r1_non_iterable_int_input_raises_type_error():
    with pytest.raises(TypeError):
        triples_sum_to_zero(5)


def test_r1_string_input_with_numeric_sum_behaviour():
    # Strings não somam com "+" de forma numérica; a soma de três
    # strings de um caractere nunca é igual a 0 (int), logo False.
    assert triples_sum_to_zero(["a", "b", "c"]) is False


def test_r1_tuple_input_works_like_list():
    assert triples_sum_to_zero((1, 3, -2, 1)) is True
    assert triples_sum_to_zero((1, 2, 3)) is False


def test_r1_float_values_exact_zero_sum_returns_true():
    assert triples_sum_to_zero([0.5, 0.25, -0.75]) is True


def test_r1_float_values_not_exact_zero_returns_false():
    assert triples_sum_to_zero([0.1, 0.2, -0.3]) is False
