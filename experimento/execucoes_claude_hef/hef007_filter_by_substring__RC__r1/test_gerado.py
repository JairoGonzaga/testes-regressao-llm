import pytest
from alvo import filter_by_substring


# R1 — Filtra a lista mantendo apenas as strings que contêm a substring fornecida.


def test_r1_docstring_exemplo_lista_vazia():
    # Exemplo da docstring: entrada vazia retorna lista vazia
    assert filter_by_substring([], 'a') == []


def test_r1_docstring_exemplo_filtragem():
    # Exemplo da docstring
    assert filter_by_substring(['abc', 'bacd', 'cde', 'array'], 'a') == ['abc', 'bacd', 'array']


def test_r1_retorna_lista_nova_e_nao_altera_entrada():
    entrada = ['abc', 'bacd', 'cde', 'array']
    copia = list(entrada)
    resultado = filter_by_substring(entrada, 'a')
    assert resultado is not entrada
    assert entrada == copia


def test_r1_preserva_ordem_original():
    entrada = ['zza', 'ab', 'xa', 'a']
    assert filter_by_substring(entrada, 'a') == ['zza', 'ab', 'xa', 'a']


def test_r1_preserva_duplicatas():
    entrada = ['abc', 'abc', 'xyz', 'abc']
    assert filter_by_substring(entrada, 'ab') == ['abc', 'abc', 'abc']


def test_r1_nenhuma_string_contem_substring():
    assert filter_by_substring(['abc', 'bacd', 'cde'], 'z') == []


def test_r1_todas_strings_contem_substring():
    assert filter_by_substring(['aa', 'ba', 'ca'], 'a') == ['aa', 'ba', 'ca']


def test_r1_substring_vazia_retorna_todas_as_strings():
    # '' in x é True para qualquer string, inclusive a vazia
    entrada = ['abc', '', 'xyz']
    assert filter_by_substring(entrada, '') == ['abc', '', 'xyz']


def test_r1_lista_vazia_com_substring_vazia():
    assert filter_by_substring([], '') == []


def test_r1_string_vazia_na_lista_so_casa_com_substring_vazia():
    entrada = ['', 'a']
    assert filter_by_substring(entrada, 'a') == ['a']
    assert filter_by_substring(entrada, '') == ['', 'a']


def test_r1_substring_igual_a_string_inteira():
    assert filter_by_substring(['abc', 'abd'], 'abc') == ['abc']


def test_r1_substring_maior_que_a_string():
    assert filter_by_substring(['ab', 'a'], 'abc') == []


def test_r1_substring_no_inicio_meio_e_fim():
    entrada = ['xab', 'axb', 'xba', 'zzz']
    assert filter_by_substring(entrada, 'ab') == ['xab']
    assert filter_by_substring(entrada, 'x') == ['xab', 'axb', 'xba']


def test_r1_distingue_maiusculas_de_minusculas():
    assert filter_by_substring(['Abc', 'abc'], 'a') == ['abc']
    assert filter_by_substring(['Abc', 'abc'], 'A') == ['Abc']


def test_r1_substring_com_espacos_e_caracteres_especiais():
    entrada = ['a b', 'ab', 'a.b', 'a\tb']
    assert filter_by_substring(entrada, ' ') == ['a b']
    assert filter_by_substring(entrada, '.') == ['a.b']
    assert filter_by_substring(entrada, '\t') == ['a\tb']




def test_r1_substring_com_multiplas_ocorrencias():
    assert filter_by_substring(['aaaa', 'aba'], 'aa') == ['aaaa']


def test_r1_substring_nao_nula_mas_lista_com_um_elemento():
    assert filter_by_substring(['a'], 'a') == ['a']
    assert filter_by_substring(['b'], 'a') == []


def test_r1_tipo_de_retorno_e_list():
    resultado = filter_by_substring(['abc'], 'a')
    assert isinstance(resultado, list)


def test_r1_entrada_invalida_none_na_lista_levanta_typeerror():
    # 'substring in None' levanta TypeError
    with pytest.raises(TypeError):
        filter_by_substring([None], 'a')


def test_r1_entrada_invalida_lista_none_levanta_typeerror():
    # Iterar sobre None levanta TypeError
    with pytest.raises(TypeError):
        filter_by_substring(None, 'a')


def test_r1_entrada_invalida_substring_none_levanta_typeerror():
    # 'in' com substring None e string levanta TypeError
    with pytest.raises(TypeError):
        filter_by_substring(['abc'], None)


def test_r1_entrada_invalida_elemento_nao_string_levanta_typeerror():
    # 'a' in 123 levanta TypeError
    with pytest.raises(TypeError):
        filter_by_substring([123], 'a')
