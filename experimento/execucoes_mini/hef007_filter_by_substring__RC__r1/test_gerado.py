import pytest
from alvo import filter_by_substring


# R1 — Filtrar lista de strings mantendo apenas as que contêm a substring.


def test_r1_lista_vazia_retorna_lista_vazia():
    assert filter_by_substring([], 'a') == []


def test_r1_exemplo_da_docstring():
    assert filter_by_substring(['abc', 'bacd', 'cde', 'array'], 'a') == ['abc', 'bacd', 'array']


def test_r1_nenhuma_string_contem_substring_retorna_vazia():
    assert filter_by_substring(['abc', 'bacd', 'cde'], 'z') == []


def test_r1_todas_strings_contem_substring_retorna_todas():
    entrada = ['abc', 'bacd', 'cabana']
    assert filter_by_substring(entrada, 'a') == ['abc', 'bacd', 'cabana']


def test_r1_preserva_ordem_original():
    assert filter_by_substring(['xa', 'ya', 'za'], 'a') == ['xa', 'ya', 'za']
    assert filter_by_substring(['za', 'ya', 'xa'], 'a') == ['za', 'ya', 'xa']


def test_r1_mantem_duplicatas():
    assert filter_by_substring(['ab', 'ab', 'cd'], 'a') == ['ab', 'ab']


def test_r1_substring_vazia_retorna_todas_as_strings():
    # '' in x é True para qualquer string, inclusive a vazia
    assert filter_by_substring(['abc', '', 'x'], '') == ['abc', '', 'x']


def test_r1_string_vazia_na_lista_so_casa_com_substring_vazia():
    assert filter_by_substring(['', 'a'], 'a') == ['a']
    assert filter_by_substring(['', 'a'], '') == ['', 'a']


def test_r1_substring_igual_a_string_inteira():
    assert filter_by_substring(['abc', 'abd'], 'abc') == ['abc']


def test_r1_substring_maior_que_a_string_nao_casa():
    assert filter_by_substring(['ab'], 'abc') == []




def test_r1_comparacao_sensivel_a_maiusculas():
    assert filter_by_substring(['ABC', 'abc'], 'a') == ['abc']
    assert filter_by_substring(['ABC', 'abc'], 'A') == ['ABC']


def test_r1_caracteres_especiais_e_unicode():
    entrada = ['a.b', 'a*b', 'ação', 'mão']
    assert filter_by_substring(entrada, '.') == ['a.b']
    assert filter_by_substring(entrada, '*') == ['a*b']
    assert filter_by_substring(entrada, 'ç') == ['ação']
    assert filter_by_substring(entrada, 'ão') == ['ação', 'mão']


def test_r1_substring_com_espacos_nao_e_trimada():
    assert filter_by_substring(['a b', 'ab'], ' ') == ['a b']
    assert filter_by_substring(['a b', 'ab'], 'a ') == ['a b']


def test_r1_retorna_nova_lista_sem_alterar_entrada():
    entrada = ['abc', 'xyz']
    resultado = filter_by_substring(entrada, 'a')
    assert resultado == ['abc']
    assert entrada == ['abc', 'xyz']
    assert resultado is not entrada


def test_r1_retorna_tipo_lista():
    assert isinstance(filter_by_substring(['a'], 'a'), list)
    assert isinstance(filter_by_substring([], 'a'), list)


def test_r1_entrada_invalida_lista_none_levanta_typeerror():
    with pytest.raises(TypeError):
        filter_by_substring(None, 'a')


def test_r1_entrada_invalida_substring_none_levanta_typeerror():
    with pytest.raises(TypeError):
        filter_by_substring(['abc'], None)


def test_r1_elemento_nao_string_levanta_typeerror():
    with pytest.raises(TypeError):
        filter_by_substring(['abc', 123], 'a')
