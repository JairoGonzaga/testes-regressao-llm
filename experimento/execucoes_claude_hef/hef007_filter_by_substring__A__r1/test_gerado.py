import pytest
from alvo import filter_by_substring


# R1 — Filtrar a lista de strings mantendo apenas as que contêm a substring dada


def test_r1_lista_vazia_retorna_lista_vazia():
    # R1: entrada vazia (lista vazia) resulta em lista vazia
    assert filter_by_substring([], 'a') == []


def test_r1_exemplo_da_docstring_mantem_apenas_strings_com_substring():
    # R1: exemplo documentado na docstring
    entrada = ['abc', 'bacd', 'cde', 'array']
    assert filter_by_substring(entrada, 'a') == ['abc', 'bacd', 'array']


def test_r1_nenhuma_string_contem_substring_retorna_lista_vazia():
    # R1: quando nenhum elemento contém a substring, o resultado é vazio
    assert filter_by_substring(['abc', 'bcd', 'cde'], 'z') == []


def test_r1_todas_as_strings_contem_substring_retorna_todas():
    # R1: quando todos os elementos contêm a substring, todos são mantidos
    entrada = ['abc', 'bac', 'cab']
    assert filter_by_substring(entrada, 'a') == ['abc', 'bac', 'cab']


def test_r1_preserva_ordem_original_da_lista():
    # R1: o filtro mantém a ordem relativa dos elementos da entrada
    entrada = ['xa', 'ya', 'zz', 'aa']
    assert filter_by_substring(entrada, 'a') == ['xa', 'ya', 'aa']


def test_r1_substring_pode_estar_em_qualquer_posicao_da_string():
    # R1: a substring é verificada em qualquer posição (início, meio, fim)
    entrada = ['inicio', 'meio_x_meio', 'fim_x']
    assert filter_by_substring(entrada, 'x') == ['meio_x_meio', 'fim_x']


def test_r1_substring_igual_a_string_inteira_e_mantida():
    # R1: uma string que é exatamente igual à substring a contém
    assert filter_by_substring(['abc', 'def'], 'abc') == ['abc']


def test_r1_correspondencia_e_sensivel_a_maiusculas_e_minusculas():
    # R1: "contém" é uma correspondência literal de substring
    assert filter_by_substring(['ABC', 'abc'], 'a') == ['abc']


def test_r1_string_vazia_na_lista_so_e_mantida_se_substring_for_vazia():
    # R1 (valor-limite): '' só é contida em uma string se a substring for ''
    entrada = ['', 'a', 'b']
    assert filter_by_substring(entrada, 'a') == ['a']


def test_r1_substring_vazia_contida_em_todas_as_strings():
    # R1 (valor-limite): a substring vazia é contida em qualquer string
    entrada = ['abc', '', 'xyz']
    assert filter_by_substring(entrada, '') == ['abc', '', 'xyz']


def test_r1_entrada_com_elementos_repetidos_mantem_repeticoes():
    # R1: elementos duplicados que satisfazem a regra são mantidos
    entrada = ['a1', 'b', 'a1', 'c']
    assert filter_by_substring(entrada, 'a') == ['a1', 'a1']
