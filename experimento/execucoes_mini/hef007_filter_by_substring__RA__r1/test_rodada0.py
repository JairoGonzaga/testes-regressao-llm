import pytest
from alvo import filter_by_substring


# ---------------------------------------------------------------------------
# R1 — Filtra a lista de strings mantendo apenas as que contêm a substring.
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_lista_vazia():
    # Exemplo da docstring: lista vazia retorna lista vazia.
    assert filter_by_substring([], 'a') == []


def test_r1_exemplo_docstring_filtragem_basica():
    # Exemplo da docstring: mantém apenas as strings que contêm 'a'.
    assert filter_by_substring(['abc', 'bacd', 'cde', 'array'], 'a') == ['abc', 'bacd', 'array']


def test_r1_preserva_ordem_original():
    entrada = ['zeta_a', 'beta_a', 'alfa_a']
    assert filter_by_substring(entrada, 'a') == ['zeta_a', 'beta_a', 'alfa_a']


def test_r1_nenhuma_string_contem_substring():
    assert filter_by_substring(['abc', 'def', 'ghi'], 'z') == []


def test_r1_todas_strings_contem_substring():
    assert filter_by_substring(['abc', 'bac', 'cab'], 'a') == ['abc', 'bac', 'cab']


def test_r1_lista_vazia_com_substring_vazia():
    assert filter_by_substring([], '') == []


def test_r1_substring_vazia_mantem_todas_as_strings():
    # '' in x é True para qualquer string, inclusive a vazia.
    assert filter_by_substring(['abc', '', 'xyz'], '') == ['abc', '', 'xyz']


def test_r1_string_vazia_na_lista_so_passa_com_substring_vazia():
    assert filter_by_substring([''], 'a') == []
    assert filter_by_substring([''], '') == ['']


def test_r1_substring_igual_a_string_inteira():
    assert filter_by_substring(['abc', 'abcd', 'xabc'], 'abc') == ['abc', 'abcd', 'xabc']


def test_r1_substring_maior_que_a_string():
    assert filter_by_substring(['ab', 'a'], 'abc') == []


def test_r1_substring_no_inicio_meio_e_fim():
    entrada = ['xa', 'axb', 'bxa', 'nenhum']
    assert filter_by_substring(entrada, 'a') == ['xa', 'axb', 'bxa']


def test_r1_diferencia_maiusculas_e_minusculas():
    assert filter_by_substring(['ABC', 'abc', 'AbC'], 'a') == ['abc']
    assert filter_by_substring(['ABC', 'abc', 'AbC'], 'A') == ['ABC', 'AbC']


def test_r1_substring_com_espacos_e_caracteres_especiais():
    entrada = ['a b', 'ab', 'a-b', 'a.b']
    assert filter_by_substring(entrada, ' ') == ['a b']
    assert filter_by_substring(entrada, '-') == ['a-b']
    assert filter_by_substring(entrada, '.') == ['a.b']


def test_r1_substring_multicaractere():
    entrada = ['hello world', 'hello', 'world', 'helo']
    assert filter_by_substring(entrada, 'hello') == ['hello world', 'hello']


def test_r1_substring_unicode():
    entrada = ['ação', 'acao', 'coração', 'xyz']
    assert filter_by_substring(entrada, 'ç') == ['ação', 'coração']


def test_r1_strings_duplicadas_sao_mantidas():
    entrada = ['abc', 'abc', 'xyz', 'abc']
    assert filter_by_substring(entrada, 'a') == ['abc', 'abc', 'abc']


def test_r1_nao_modifica_lista_original():
    entrada = ['abc', 'xyz', 'bac']
    copia = list(entrada)
    filter_by_substring(entrada, 'a')
    assert entrada == copia


def test_r1_retorna_nova_lista():
    entrada = ['abc']
    resultado = filter_by_substring(entrada, 'a')
    assert resultado is not entrada
    assert isinstance(resultado, list)


def test_r1_retorno_e_lista_vazia_quando_nao_ha_match():
    resultado = filter_by_substring(['x', 'y'], 'a')
    assert resultado == []
    assert isinstance(resultado, list)


def test_r1_entrada_invalida_none_na_lista_levanta_typeerror():
    # 'substring in None' não é suportado: comportamento atual é TypeError.
    with pytest.raises(TypeError):
        filter_by_substring([None], 'a')


def test_r1_entrada_invalida_substring_none_levanta_typeerror():
    # 'None in str' não é suportado: comportamento atual é TypeError.
    with pytest.raises(TypeError):
        filter_by_substring(['abc'], None)


def test_r1_entrada_invalida_lista_none_levanta_typeerror():
    # Iterar sobre None falha.
    with pytest.raises(TypeError):
        filter_by_substring(None, 'a')


def test_r1_entrada_invalida_elementos_nao_string_levanta_typeerror():
    # 'a' in 1 não é suportado.
    with pytest.raises(TypeError):
        filter_by_substring([1, 2, 3], 'a')
