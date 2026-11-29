import pytest
from alvo import filter_by_substring


# R1 — Filtra a lista mantendo apenas as strings que contêm a substring fornecida.

def test_r1_docstring_exemplo_lista_vazia():
    # Exemplo 1 da docstring: lista vazia retorna lista vazia
    assert filter_by_substring([], 'a') == []


def test_r1_docstring_exemplo_filtragem_basica():
    # Exemplo 2 da docstring
    assert filter_by_substring(['abc', 'bacd', 'cde', 'array'], 'a') == ['abc', 'bacd', 'array']


def test_r1_preserva_ordem_original():
    entrada = ['zeta_a', 'beta_a', 'alpha_a']
    assert filter_by_substring(entrada, 'a') == ['zeta_a', 'beta_a', 'alpha_a']


def test_r1_nenhuma_string_contem_substring_retorna_lista_vazia():
    assert filter_by_substring(['abc', 'def', 'ghi'], 'z') == []


def test_r1_todas_strings_contem_substring_retorna_todas():
    entrada = ['banana', 'cabana', 'a']
    assert filter_by_substring(entrada, 'a') == ['banana', 'cabana', 'a']


def test_r1_substring_vazia_retorna_todas_as_strings():
    # 'x' in s é sempre True quando x == '' (comportamento atual do operador in)
    entrada = ['abc', '', 'xyz']
    assert filter_by_substring(entrada, '') == ['abc', '', 'xyz']


def test_r1_substring_vazia_com_lista_vazia():
    assert filter_by_substring([], '') == []


def test_r1_string_vazia_na_lista_so_casa_com_substring_vazia():
    entrada = ['', 'a']
    assert filter_by_substring(entrada, 'a') == ['a']
    assert filter_by_substring(entrada, '') == ['', 'a']


def test_r1_substring_igual_a_string_inteira():
    assert filter_by_substring(['abc', 'abd'], 'abc') == ['abc']


def test_r1_substring_maior_que_string_nao_casa():
    assert filter_by_substring(['ab', 'abc'], 'abcd') == []


def test_r1_substring_no_inicio_meio_e_fim():
    entrada = ['xab', 'axb', 'abx', 'xyz']
    assert filter_by_substring(entrada, 'ab') == ['xab', 'abx']
    assert filter_by_substring(entrada, 'xb') == []
    assert filter_by_substring(entrada, 'x') == ['xab', 'axb', 'abx', 'xyz']


def test_r1_distingue_maiusculas_de_minusculas():
    entrada = ['Apple', 'apple', 'APPLE']
    assert filter_by_substring(entrada, 'apple') == ['apple']
    assert filter_by_substring(entrada, 'Apple') == ['Apple']
    assert filter_by_substring(entrada, 'APPLE') == ['APPLE']


def test_r1_substring_com_espacos_e_pontuacao():
    entrada = ['hello world', 'hello-world', 'helloworld']
    assert filter_by_substring(entrada, ' ') == ['hello world']
    assert filter_by_substring(entrada, '-') == ['hello-world']


def test_r1_caracteres_unicode():
    entrada = ['café', 'cafe', 'açúcar', 'acucar']
    assert filter_by_substring(entrada, 'é') == ['café']
    assert filter_by_substring(entrada, 'ú') == ['açúcar']


def test_r1_strings_com_repeticao_da_substring():
    entrada = ['aaa', 'aba', 'bbb']
    assert filter_by_substring(entrada, 'aa') == ['aaa']


def test_r1_duplicatas_na_lista_sao_mantidas():
    entrada = ['abc', 'abc', 'xyz', 'abc']
    assert filter_by_substring(entrada, 'ab') == ['abc', 'abc', 'abc']


def test_r1_retorna_nova_lista_e_nao_altera_a_entrada():
    entrada = ['abc', 'xyz']
    resultado = filter_by_substring(entrada, 'a')
    assert resultado == ['abc']
    assert entrada == ['abc', 'xyz']
    assert resultado is not entrada


def test_r1_resultado_e_do_tipo_lista():
    assert isinstance(filter_by_substring(['a'], 'a'), list)
    assert isinstance(filter_by_substring([], 'a'), list)


def test_r1_substring_numerica_em_strings():
    entrada = ['123', '456', '1234']
    assert filter_by_substring(entrada, '23') == ['123', '1234']


def test_r1_entrada_invalida_lista_com_nao_string_levanta_typeerror():
    # Comportamento atual: 'in' sobre int lança TypeError
    with pytest.raises(TypeError):
        filter_by_substring([1, 2, 3], 'a')


def test_r1_entrada_invalida_substring_nao_string_levanta_typeerror():
    # Comportamento atual: 'in' com int à direita lança TypeError
    with pytest.raises(TypeError):
        filter_by_substring(['abc'], 1)


def test_r1_entrada_invalida_lista_none_levanta_typeerror():
    with pytest.raises(TypeError):
        filter_by_substring(None, 'a')


def test_r1_entrada_invalida_substring_none_levanta_typeerror():
    with pytest.raises(TypeError):
        filter_by_substring(['abc'], None)
