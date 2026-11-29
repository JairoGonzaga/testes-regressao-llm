import pytest
from alvo import filter_by_prefix


# R1 — Filtrar lista de strings pelas que começam com um prefixo dado.

def test_r1_lista_vazia_retorna_lista_vazia():
    assert filter_by_prefix([], 'a') == []


def test_r1_exemplo_da_docstring():
    assert filter_by_prefix(['abc', 'bcd', 'cde', 'array'], 'a') == ['abc', 'array']


def test_r1_nenhuma_string_comeca_com_prefixo_retorna_vazio():
    assert filter_by_prefix(['abc', 'bcd', 'cde'], 'z') == []


def test_r1_todas_strings_comecam_com_prefixo():
    assert filter_by_prefix(['abc', 'abd', 'abe'], 'ab') == ['abc', 'abd', 'abe']


def test_r1_preserva_ordem_original():
    assert filter_by_prefix(['array', 'abc', 'apple'], 'a') == ['array', 'abc', 'apple']


def test_r1_preserva_duplicatas():
    assert filter_by_prefix(['abc', 'abc', 'bcd'], 'a') == ['abc', 'abc']


def test_r1_prefixo_vazio_retorna_todas_as_strings():
    # str.startswith('') é sempre True
    assert filter_by_prefix(['abc', 'bcd', ''], '') == ['abc', 'bcd', '']


def test_r1_lista_com_uma_string_que_casa():
    assert filter_by_prefix(['abc'], 'a') == ['abc']


def test_r1_lista_com_uma_string_que_nao_casa():
    assert filter_by_prefix(['bcd'], 'a') == []


def test_r1_string_igual_ao_prefixo_casa():
    assert filter_by_prefix(['a', 'ab', 'b'], 'a') == ['a', 'ab']


def test_r1_prefixo_maior_que_a_string_nao_casa():
    assert filter_by_prefix(['a', 'ab'], 'abc') == []


def test_r1_comparacao_e_sensivel_a_maiusculas():
    assert filter_by_prefix(['Abc', 'abc'], 'a') == ['abc']


def test_r1_prefixo_no_meio_da_string_nao_casa():
    assert filter_by_prefix(['xabc', 'abcx'], 'abc') == ['abcx']


def test_r1_strings_vazias_na_lista_so_casam_com_prefixo_vazio():
    assert filter_by_prefix(['', 'a'], 'a') == ['a']
    assert filter_by_prefix(['', 'a'], '') == ['', 'a']


def test_r1_caracteres_unicode():
    assert filter_by_prefix(['ção', 'casa', 'ação'], 'ç') == ['ção']


def test_r1_retorna_nova_lista_nao_a_original():
    entrada = ['abc', 'bcd']
    saida = filter_by_prefix(entrada, 'a')
    assert saida == ['abc']
    assert saida is not entrada
    assert entrada == ['abc', 'bcd']


def test_r1_entrada_invalida_lista_none_levanta_typeerror():
    with pytest.raises(TypeError):
        filter_by_prefix(None, 'a')


def test_r1_entrada_invalida_prefixo_none_levanta_typeerror():
    with pytest.raises(TypeError):
        filter_by_prefix(['abc'], None)


def test_r1_elemento_nao_string_levanta_attributeerror():
    with pytest.raises(AttributeError):
        filter_by_prefix(['abc', 123], 'a')
