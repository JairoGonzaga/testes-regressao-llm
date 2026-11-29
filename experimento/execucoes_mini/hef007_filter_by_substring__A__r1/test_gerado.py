import pytest
from alvo import filter_by_substring


# R1 — Filtrar a lista de strings mantendo apenas as que contêm a substring dada.

def test_r1_lista_vazia_retorna_lista_vazia():
    # Exemplo da docstring: entrada vazia produz saída vazia.
    assert filter_by_substring([], 'a') == []


def test_r1_exemplo_da_docstring_filtra_por_a():
    # Exemplo da docstring: mantém apenas as strings que contêm 'a', na ordem original.
    entrada = ['abc', 'bacd', 'cde', 'array']
    assert filter_by_substring(entrada, 'a') == ['abc', 'bacd', 'array']


def test_r1_preserva_ordem_original_dos_elementos():
    entrada = ['zeta', 'alfa', 'beta', 'gama']
    assert filter_by_substring(entrada, 'a') == ['zeta', 'alfa', 'beta', 'gama']


def test_r1_nenhuma_string_contem_a_substring_retorna_vazia():
    entrada = ['abc', 'bacd', 'cde']
    assert filter_by_substring(entrada, 'xyz') == []


def test_r1_todas_as_strings_contem_a_substring():
    entrada = ['abc', 'bacd', 'array']
    assert filter_by_substring(entrada, 'a') == ['abc', 'bacd', 'array']


def test_r1_substring_no_meio_da_string_e_considerada():
    entrada = ['xxcatyy', 'dog', 'bobcat']
    assert filter_by_substring(entrada, 'cat') == ['xxcatyy', 'bobcat']


def test_r1_substring_no_inicio_e_no_fim_da_string_e_considerada():
    entrada = ['inicio_x', 'x_fim', 'nenhum']
    assert filter_by_substring(entrada, 'x') == ['inicio_x', 'x_fim']


def test_r1_string_igual_a_substring_e_mantida():
    # Uma string é considerada contendo a si mesma.
    entrada = ['abc', 'def']
    assert filter_by_substring(entrada, 'abc') == ['abc']


def test_r1_distingue_maiusculas_de_minusculas():
    # A comparação de substring é exata: 'A' não é o mesmo que 'a'.
    entrada = ['Abc', 'abc', 'XYZ']
    assert filter_by_substring(entrada, 'a') == ['abc']


def test_r1_strings_repetidas_sao_mantidas():
    entrada = ['abc', 'abc', 'xyz']
    assert filter_by_substring(entrada, 'a') == ['abc', 'abc']


def test_r1_string_vazia_na_lista_nao_contem_substring_nao_vazia():
    entrada = ['', 'a', 'b']
    assert filter_by_substring(entrada, 'a') == ['a']


def test_r1_substring_vazia_e_contida_em_todas_as_strings():
    # Fronteira: a substring vazia está presente em qualquer string.
    entrada = ['abc', '', 'xyz']
    assert filter_by_substring(entrada, '') == ['abc', '', 'xyz']


def test_r1_lista_vazia_com_substring_vazia_retorna_lista_vazia():
    assert filter_by_substring([], '') == []
