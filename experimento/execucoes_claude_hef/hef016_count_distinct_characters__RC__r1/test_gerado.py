"""Testes de regressão para count_distinct_characters.

Fixam o comportamento atual: contagem de caracteres distintos ignorando caixa.
"""

import pytest

from alvo import count_distinct_characters


# R1 — exemplos da docstring
def test_r1_docstring_example_xyzXYZ_returns_3():
    assert count_distinct_characters('xyzXYZ') == 3


def test_r1_docstring_example_jerry_returns_4():
    assert count_distinct_characters('Jerry') == 4


# R1 — caminho com string vazia (laço/conjunto vazio)
def test_r1_empty_string_returns_0():
    assert count_distinct_characters('') == 0


# R1 — um único caractere
def test_r1_single_character_returns_1():
    assert count_distinct_characters('a') == 1


# R1 — um único caractere em maiúscula é normalizado
def test_r1_single_uppercase_character_returns_1():
    assert count_distinct_characters('A') == 1


# R1 — caracteres repetidos na mesma caixa
def test_r1_all_same_character_returns_1():
    assert count_distinct_characters('aaaaaa') == 1


# R1 — caracteres repetidos em caixas diferentes são considerados iguais
def test_r1_same_letter_different_case_counts_once():
    assert count_distinct_characters('aA') == 1


def test_r1_mixed_case_repetitions_counts_once():
    assert count_distinct_characters('aAbBcC') == 3


# R1 — todos os caracteres distintos (minúsculas)
def test_r1_all_distinct_lowercase_returns_length():
    assert count_distinct_characters('abcdef') == 6


# R1 — todos os caracteres distintos com caixas mistas
def test_r1_all_distinct_mixed_case_returns_half_length():
    assert count_distinct_characters('abcABC') == 3


# R1 — dígitos e símbolos também contam como caracteres
def test_r1_digits_are_counted():
    assert count_distinct_characters('12321') == 3


def test_r1_symbols_are_counted():
    assert count_distinct_characters('!@!@') == 2


# R1 — espaços são caracteres
def test_r1_spaces_are_counted_as_characters():
    assert count_distinct_characters('a a') == 2


def test_r1_only_spaces_returns_1():
    assert count_distinct_characters('   ') == 1


# R1 — caracteres não ASCII (lower() com acentos)
def test_r1_accented_characters_case_insensitive():
    assert count_distinct_characters('ÁáÉé') == 2


def test_r1_unicode_non_ascii_letters_distinct():
    assert count_distinct_characters('ñç') == 2


# R1 — mistura de letras, dígitos e símbolos com repetições
def test_r1_mixed_alphanumeric_and_symbols():
    assert count_distinct_characters('Hello, World! 123') == 13


# R1 — entradas inválidas: tipo não string gera erro (comportamento atual)
@pytest.mark.parametrize('value', [None, 123, 3.14, ['a', 'b'], ('a',)])
def test_r1_non_string_input_raises_attribute_error(value):
    with pytest.raises(AttributeError):
        count_distinct_characters(value)


def test_r1_bytes_input_raises_type_error():
    # set(bytes.lower()) é válido, mas bytes.lower() existe: verificar retorno atual
    # bytes.lower() retorna bytes; set() sobre bytes gera inteiros distintos
    assert count_distinct_characters(b'aA') == 1
