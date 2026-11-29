import pytest

from alvo import is_palindrome


# R1 — Verifica se a string fornecida é um palíndromo (exemplos da docstring)

def test_r1_empty_string_is_palindrome():
    assert is_palindrome('') is True


def test_r1_odd_length_palindrome_aba():
    assert is_palindrome('aba') is True


def test_r1_all_same_chars_is_palindrome():
    assert is_palindrome('aaaaa') is True


def test_r1_non_palindrome_zbcd():
    assert is_palindrome('zbcd') is False


# R1 — Caminho do laço: o loop percorre len(text) iterações; o retorno True
# só ocorre após todas as comparações passarem.

def test_r1_single_char_is_palindrome():
    # Um caractere: i=0 compara text[0] com text[0], sempre igual.
    assert is_palindrome('a') is True


def test_r1_two_equal_chars_is_palindrome():
    # Comprimento par, par de caracteres iguais.
    assert is_palindrome('aa') is True


def test_r1_two_different_chars_is_not_palindrome():
    # Comprimento par, primeiro par diferente -> retorno False na 1ª iteração.
    assert is_palindrome('ab') is False


def test_r1_even_length_palindrome():
    assert is_palindrome('abba') is True


def test_r1_even_length_non_palindrome_mismatch_at_inner_pair():
    # Primeiro e último iguais, mas o par interno diverge.
    assert is_palindrome('abca') is False


def test_r1_odd_length_non_palindrome_mismatch_at_middle_neighbour():
    # Comprimento ímpar; diferença entre vizinhos do centro.
    assert is_palindrome('abcbda') is False


def test_r1_mismatch_only_in_last_pair_detected():
    # Diferença apenas no par mais externo (i=0 e i=n-1).
    assert is_palindrome('abcda') is False


def test_r1_mismatch_in_second_half_only():
    # Primeira metade espelhada, falha só na segunda metade.
    assert is_palindrome('racebcar') is False


def test_r1_longer_palindrome_odd_length():
    assert is_palindrome('racecar') is True


def test_r1_longer_palindrome_even_length():
    assert is_palindrome('amanaplanacanalpanama'[:-1] + 'a' if False else 'abccba') is True


def test_r1_palindrome_with_spaces_is_significant():
    # O código não normaliza espaços: a comparação é literal.
    assert is_palindrome('a a') is True
    assert is_palindrome('a  a') is True
    assert is_palindrome('ab a') is False


def test_r1_case_sensitive_comparison():
    # Comparação literal: maiúsculas e minúsculas são diferentes.
    assert is_palindrome('Aa') is False
    assert is_palindrome('aA') is False
    assert is_palindrome('Aba') is False


def test_r1_non_ascii_characters_palindrome():
    assert is_palindrome('ação') is False
    assert is_palindrome('ááá') is True
    assert is_palindrome('é') is True


def test_r1_punctuation_is_significant():
    assert is_palindrome('a!a') is True
    assert is_palindrome('a!b') is False


def test_r1_digits_as_text():
    assert is_palindrome('12321') is True
    assert is_palindrome('12345') is False


def test_r1_mismatch_at_index_one_from_each_end():
    # Divergência logo após as extremidades: índices 1 e n-2.
    assert is_palindrome('xaybx') is False
    assert is_palindrome('xyyx') is True
