import pytest
from alvo import match_parens


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_example_yes():
    assert match_parens(['()(', ')']) == 'Yes'


def test_r1_docstring_example_no():
    assert match_parens([')', ')']) == 'No'


# ---------------------------------------------------------------------------
# R1 — Caminho check(): contagem (val) e retorno True/False
# ---------------------------------------------------------------------------

def test_r1_both_empty_strings_is_yes():
    # check('') -> val == 0 -> True
    assert match_parens(['', '']) == 'Yes'


def test_r1_one_empty_string_balanced_other_is_yes():
    assert match_parens(['', '()']) == 'Yes'
    assert match_parens(['()', '']) == 'Yes'


def test_r1_one_empty_string_unbalanced_is_no():
    assert match_parens(['', '(']) == 'No'
    assert match_parens([')', '']) == 'No'


def test_r1_single_open_parens_is_no():
    # val termina em 1 (!= 0) -> False
    assert match_parens(['(', '(']) == 'No'


def test_r1_single_close_parens_is_no():
    # val fica negativo logo no primeiro caractere -> False
    assert match_parens([')', ')']) == 'No'


def test_r1_open_then_close_balanced_is_yes():
    assert match_parens(['(', ')']) == 'Yes'
    assert match_parens([')', '(']) == 'Yes'


def test_r1_close_before_open_only_order_fixes_it():
    # S1 = ')(' falha (val<0), S2 = '()' passa -> 'Yes'
    assert match_parens([')', '(']) == 'Yes'


# ---------------------------------------------------------------------------
# R1 — Ramo `if val < 0` (valor-limite: -1 vs 0)
# ---------------------------------------------------------------------------

def test_r1_val_exactly_zero_not_negative_is_not_rejected():
    # '()' nunca fica negativo; val == 0 não dispara o return False antecipado
    assert match_parens(['()', '']) == 'Yes'


def test_r1_val_hits_minus_one_is_rejected_early():
    # ')' -> val == -1 < 0 -> False no caminho S1; S2 igual -> 'No'
    assert match_parens([')', '']) == 'No'


def test_r1_val_minus_one_then_recovers_still_rejected():
    # ')()' : val vai a -1 antes de recuperar -> check False
    # '()' + ')' ... ambos S1/S2 começam com ')' ou passam por -1
    assert match_parens([')(', ')']) == 'No'


# ---------------------------------------------------------------------------
# R1 — Ramo `return True if val == 0 else False` (valor-limite: 0 vs != 0)
# ---------------------------------------------------------------------------

def test_r1_final_val_positive_is_rejected():
    # '((' -> val final == 2 != 0 -> False
    assert match_parens(['((', '']) == 'No'


def test_r1_final_val_one_is_rejected():
    assert match_parens(['(', '()']) == 'No'


def test_r1_final_val_zero_is_accepted():
    assert match_parens(['((', '))']) == 'Yes'


# ---------------------------------------------------------------------------
# R1 — Caminho `if i == '(' ... else` (qualquer caractere que não '(' conta
# como fechamento; comportamento atual, fixado para regressão)
# ---------------------------------------------------------------------------

def test_r1_non_open_char_counted_as_close_when_unbalanced():
    # 'x' não é '(' -> tratado como ')' -> val = -1 -> False
    assert match_parens(['x', '']) == 'No'


def test_r1_non_open_char_counted_as_close_balanced_with_open():
    # '(x' : '(' -> +1, 'x' -> -1 -> val == 0 -> True
    assert match_parens(['(x', '']) == 'Yes'


# ---------------------------------------------------------------------------
# R1 — Concatenação em ambas as ordens (S1 = lst[0]+lst[1], S2 = lst[1]+lst[0])
# ---------------------------------------------------------------------------

def test_r1_only_s1_order_valid():
    # S1 = '()' + '(' ... escolha: lst = ['()', ')'] -> S1='())' falha, S2=')()' falha
    assert match_parens(['()', ')']) == 'No'


def test_r1_only_s2_order_valid_when_s1_fails():
    # lst = ['(', '()'] -> S1 = '(()' falha, S2 = '()(' falha
    assert match_parens(['(', '()']) == 'No'
    # lst = [')(', '()'] -> S1 = ')(()' falha, S2 = '()' + ')(' = '())(' falha
    assert match_parens([')(', '()']) == 'No'
    # lst = ['()(', ')'] -> S1 = '()()'... só S1 '()(' + ')' = '()()' passa
    assert match_parens(['()(', ')']) == 'Yes'


def test_r1_s2_rescues_when_s1_invalid():
    # lst = [')', '('] -> S1 = ')(' falha; S2 = '()' passa
    assert match_parens([')', '(']) == 'Yes'


def test_r1_s1_rescues_when_s2_invalid():
    # lst = ['(', ')'] -> S1 = '()' passa; S2 = ')(' falha
    assert match_parens(['(', ')']) == 'Yes'


def test_r1_neither_order_valid_is_no():
    assert match_parens(['))', '((']) == 'No'
    assert match_parens(['(()', ')))']) == 'No'


# ---------------------------------------------------------------------------
# R1 — Laço vazio e entradas mais longas
# ---------------------------------------------------------------------------

def test_r1_longer_balanced_inputs_is_yes():
    assert match_parens(['(())', '()()']) == 'Yes'


def test_r1_longer_unbalanced_inputs_is_no():
    assert match_parens(['(())(', '()()(']) == 'No'


def test_r1_nested_balanced_across_boundary_is_yes():
    # '((' + '))' -> '(())' balanceado
    assert match_parens(['((', '))']) == 'Yes'


def test_r1_balanced_only_via_reversed_concatenation():
    # S1 = ')' + '()' = ')()' falha; S2 = '()' + ')' = '())' falha...
    # usar: [')(', '(' ... ] -> S1 = ')((' ... mantemos caso verificável:
    # lst = [')', '()(']  -> S1 = ')()(' falha; S2 = '()(' + ')' = '()()' passa
    assert match_parens([')', '()(']) == 'Yes'


# ---------------------------------------------------------------------------
# Entradas inválidas (comportamento atual observado)
# ---------------------------------------------------------------------------

def test_invalid_empty_list_raises_index_error():
    # lst[0] não existe
    with pytest.raises(IndexError):
        match_parens([])


def test_invalid_single_element_list_raises_index_error():
    # lst[1] não existe
    with pytest.raises(IndexError):
        match_parens(['()'])


def test_invalid_non_string_element_raises_type_error():
    # concatenação de str com int -> TypeError
    with pytest.raises(TypeError):
        match_parens(['()', 1])


def test_invalid_none_element_raises_type_error():
    with pytest.raises(TypeError):
        match_parens([None, '()'])


def test_invalid_three_elements_ignores_extra():
    # só lst[0] e lst[1] são usados
    assert match_parens(['()', ')', '(']) == 'No'
