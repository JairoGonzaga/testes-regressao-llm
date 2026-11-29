import pytest
from typing import List

from alvo import concatenate


# R1 — Concatena uma lista de strings em uma única string

def test_r1_lista_vazia_retorna_string_vazia():
    assert concatenate([]) == ''


def test_r1_exemplo_da_docstring_abc():
    assert concatenate(['a', 'b', 'c']) == 'abc'


def test_r1_uma_unica_string_retorna_a_propria_string():
    assert concatenate(['xyz']) == 'xyz'


def test_r1_uma_unica_string_vazia_retorna_string_vazia():
    assert concatenate(['']) == ''


def test_r1_multiplas_strings_vazias_retornam_string_vazia():
    assert concatenate(['', '', '']) == ''


def test_r1_strings_vazias_intercaladas_sao_ignoradas_na_concatenacao():
    assert concatenate(['a', '', 'b', '', 'c']) == 'abc'


def test_r1_strings_vazias_no_inicio_e_no_fim():
    assert concatenate(['', 'a', 'b', '']) == 'ab'


def test_r1_preserva_ordem_dos_elementos():
    assert concatenate(['c', 'a', 'b']) == 'cab'
    assert concatenate(['b', 'a']) == 'ba'


def test_r1_nao_adiciona_separador_entre_elementos():
    assert concatenate(['ab', 'cd']) == 'abcd'
    assert concatenate([' ', 'x']) == ' x'


def test_r1_preserva_espacos_e_quebras_de_linha():
    assert concatenate(['a ', ' b', '\n', 'c']) == 'a  b\nc'


def test_r1_strings_multicaractere():
    assert concatenate(['hello', ' ', 'world']) == 'hello world'


def test_r1_preserva_caixa_das_letras():
    assert concatenate(['A', 'b', 'C']) == 'AbC'


def test_r1_caracteres_unicode_e_acentuados():
    assert concatenate(['ação', ' ', 'ñ', ' ', '日本']) == 'ação ñ 日本'


def test_r1_emojis_sao_concatenados_corretamente():
    assert concatenate(['😀', '🚀']) == '😀🚀'


def test_r1_strings_com_digitos_e_simbolos():
    assert concatenate(['1', '2', '+', '3']) == '12+3'


def test_r1_lista_grande_de_strings():
    entrada: List[str] = [str(i) for i in range(1000)]
    esperado = ''.join(str(i) for i in range(1000))
    assert concatenate(entrada) == esperado


def test_r1_string_longa_unica():
    s = 'x' * 10000
    assert concatenate([s]) == s


def test_r1_resultado_e_do_tipo_str():
    assert isinstance(concatenate(['a', 'b']), str)
    assert isinstance(concatenate([]), str)


def test_r1_nao_modifica_lista_de_entrada():
    entrada = ['a', 'b', 'c']
    copia = list(entrada)
    concatenate(entrada)
    assert entrada == copia


def test_r1_chamadas_repetidas_sao_deterministicas():
    entrada = ['x', 'y', 'z']
    assert concatenate(entrada) == concatenate(entrada) == 'xyz'


# Entradas inválidas — o código atual delega a ''.join, então
# qualquer elemento não-str levanta TypeError.

def test_r1_elemento_nao_string_levanta_typeerror():
    with pytest.raises(TypeError):
        concatenate(['a', 1, 'c'])


def test_r1_none_como_elemento_levanta_typeerror():
    with pytest.raises(TypeError):
        concatenate(['a', None])


def test_r1_bytes_como_elemento_levanta_typeerror():
    with pytest.raises(TypeError):
        concatenate([b'a', b'b'])


def test_r1_entrada_nao_iteravel_levanta_typeerror():
    with pytest.raises(TypeError):
        concatenate(None)


def test_r1_string_como_entrada_concatena_caracteres():
    # Comportamento atual: iterar sobre str produz caracteres, que são str.
    assert concatenate('abc') == 'abc'
