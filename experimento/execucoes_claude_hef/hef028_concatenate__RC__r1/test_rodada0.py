import pytest
from alvo import concatenate


# R1: concatenação de lista de strings em uma única string

def test_r1_lista_vazia_retorna_string_vazia():
    assert concatenate([]) == ''


def test_r1_exemplo_da_docstring_abc():
    assert concatenate(['a', 'b', 'c']) == 'abc'


def test_r1_lista_com_um_elemento():
    assert concatenate(['x']) == 'x'


def test_r1_lista_com_um_elemento_vazio():
    assert concatenate(['']) == ''


def test_r1_varios_elementos_vazios_resultam_em_string_vazia():
    assert concatenate(['', '', '']) == ''


def test_r1_elementos_vazios_intercalados_nao_adicionam_separador():
    assert concatenate(['a', '', 'b']) == 'ab'


def test_r1_elemento_vazio_no_inicio():
    assert concatenate(['', 'abc']) == 'abc'


def test_r1_elemento_vazio_no_fim():
    assert concatenate(['abc', '']) == 'abc'


def test_r1_strings_multicaractere_sao_concatenadas_na_ordem():
    assert concatenate(['foo', 'bar', 'baz']) == 'foobarbaz'


def test_r1_preserva_ordem_dos_elementos():
    assert concatenate(['c', 'b', 'a']) == 'cba'


def test_r1_nao_adiciona_separador_entre_elementos():
    assert concatenate(['ab', 'cd']) == 'abcd'


def test_r1_preserva_espacos_e_quebras_de_linha():
    assert concatenate(['a ', ' b', '\n', 'c']) == 'a  b\nc'


def test_r1_preserva_caracteres_unicode():
    assert concatenate(['ção', 'ã', '😀']) == 'ção ã😀'.replace(' ', '')


def test_r1_preserva_maiusculas_e_minusculas():
    assert concatenate(['Ab', 'CD', 'ef']) == 'AbCDef'


def test_r1_grande_quantidade_de_elementos():
    entrada = ['x'] * 1000
    assert concatenate(entrada) == 'x' * 1000


def test_r1_resultado_e_do_tipo_str():
    assert isinstance(concatenate(['a', 'b']), str)


def test_r1_resultado_de_lista_vazia_e_do_tipo_str():
    assert isinstance(concatenate([]), str)


def test_r1_nao_modifica_lista_de_entrada():
    entrada = ['a', 'b', 'c']
    concatenate(entrada)
    assert entrada == ['a', 'b', 'c']


def test_r1_chamadas_repetidas_com_mesma_entrada_geram_mesmo_resultado():
    entrada = ['a', 'b', 'c']
    assert concatenate(entrada) == concatenate(entrada) == 'abc'


# Entradas inválidas: o código atual usa ''.join(strings), então
# qualquer elemento que não seja str levanta TypeError.

def test_r1_elemento_nao_string_levanta_type_error():
    with pytest.raises(TypeError):
        concatenate(['a', 1, 'c'])


def test_r1_none_como_elemento_levanta_type_error():
    with pytest.raises(TypeError):
        concatenate(['a', None])


def test_r1_bytes_como_elemento_levanta_type_error():
    with pytest.raises(TypeError):
        concatenate([b'a', b'b'])


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        concatenate(None)


def test_r1_entrada_string_unica_iterada_por_caractere():
    # str é iterável; ''.join itera caracteres e retorna a própria string
    assert concatenate('abc') == 'abc'
