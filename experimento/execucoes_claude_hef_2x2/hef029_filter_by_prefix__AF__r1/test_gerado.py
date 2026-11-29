import pytest
from alvo import filter_by_prefix


# R1 — Filtra a lista mantendo apenas as strings que começam com o prefixo dado.

def test_r1_lista_vazia_retorna_lista_vazia():
    # Exemplo da docstring: lista vazia de entrada.
    assert filter_by_prefix([], 'a') == []


def test_r1_filtra_strings_que_comecam_com_prefixo():
    # Exemplo da docstring.
    assert filter_by_prefix(['abc', 'bcd', 'cde', 'array'], 'a') == ['abc', 'array']


def test_r1_nenhuma_string_comeca_com_prefixo_retorna_vazia():
    assert filter_by_prefix(['abc', 'bcd', 'cde'], 'z') == []


def test_r1_todas_as_strings_comecam_com_prefixo():
    assert filter_by_prefix(['abc', 'abd', 'abe'], 'ab') == ['abc', 'abd', 'abe']


def test_r1_preserva_ordem_original_da_lista():
    assert filter_by_prefix(['array', 'abc', 'ax'], 'a') == ['array', 'abc', 'ax']


def test_r1_prefixo_deve_corresponder_ao_inicio_da_string():
    # 'bca' contém 'a' mas não começa com 'a'.
    assert filter_by_prefix(['bca', 'abc'], 'a') == ['abc']


def test_r1_string_igual_ao_prefixo_e_incluida():
    assert filter_by_prefix(['a', 'ab', 'ba'], 'a') == ['a', 'ab']


def test_r1_prefixo_vazio_mantem_todas_as_strings():
    # Fronteira: prefixo vazio é prefixo de qualquer string.
    assert filter_by_prefix(['abc', 'bcd', ''], '') == ['abc', 'bcd', '']


def test_r1_diferenca_de_maiusculas_minusculas_e_respeitada():
    assert filter_by_prefix(['Abc', 'abc'], 'a') == ['abc']


def test_r1_prefixo_maior_que_a_string_nao_e_incluido():
    assert filter_by_prefix(['ab', 'a'], 'abc') == []


def test_r1_lista_com_strings_vazias_nao_casa_com_prefixo_nao_vazio():
    assert filter_by_prefix(['', 'a'], 'a') == ['a']
