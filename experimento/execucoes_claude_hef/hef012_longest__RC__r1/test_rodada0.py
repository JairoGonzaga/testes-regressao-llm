import pytest
from typing import List, Optional

from alvo import longest


# R1 — Retorna a string mais longa da lista.
# Em caso de empate no tamanho máximo, retorna a primeira ocorrência.
# Retorna None se a lista de entrada for vazia.


def test_r1_lista_vazia_retorna_none():
    assert longest([]) is None


def test_r1_lista_vazia_retorna_none_tipo_explicito():
    result: Optional[str] = longest([])
    assert result is None
    assert not isinstance(result, str)


def test_r1_exemplo_docstring_todas_de_mesmo_tamanho_retorna_primeira():
    assert longest(['a', 'b', 'c']) == 'a'


def test_r1_exemplo_docstring_retorna_mais_longa():
    assert longest(['a', 'bb', 'ccc']) == 'ccc'


def test_r1_elemento_unico_retorna_ele_mesmo():
    assert longest(['abc']) == 'abc'


def test_r1_elemento_unico_vazio_retorna_string_vazia():
    # A string vazia é um valor válido; não deve ser confundida com None.
    assert longest(['']) == ''


def test_r1_string_vazia_nao_e_none():
    result = longest([''])
    assert result is not None
    assert result == ''


def test_r1_mais_longa_no_inicio():
    assert longest(['abcd', 'a', 'ab']) == 'abcd'


def test_r1_mais_longa_no_meio():
    assert longest(['a', 'abcd', 'ab']) == 'abcd'


def test_r1_mais_longa_no_fim():
    assert longest(['a', 'ab', 'abc']) == 'abc'


def test_r1_empate_entre_primeira_e_ultima_retorna_primeira():
    assert longest(['aa', 'b', 'cc']) == 'aa'


def test_r1_empate_retorna_primeira_ocorrencia_nao_segunda():
    assert longest(['xx', 'yy']) == 'xx'


def test_r1_empate_tres_elementos_retorna_primeira():
    assert longest(['abc', 'def', 'ghi']) == 'abc'


def test_r1_empate_no_maximo_com_menores_intercaladas_retorna_primeira_do_maximo():
    assert longest(['a', 'bbb', 'c', 'ddd', 'e']) == 'bbb'


def test_r1_empate_mesmo_conteudo_distinto_objeto_retorna_primeira():
    lista = ['same', 'same']
    resultado = longest(lista)
    assert resultado == 'same'
    assert resultado is lista[0]


def test_r1_nao_depende_de_ordem_lexicografica():
    # 'zzz' > 'aa' lexicograficamente, mas o critério é apenas o tamanho.
    assert longest(['aa', 'zzz']) == 'zzz'
    assert longest(['zzz', 'aaaa']) == 'aaaa'


def test_r1_diferenca_de_um_caractere_no_limite_superior():
    # Limite: duas strings com tamanho diferindo em 1.
    assert longest(['abc', 'abcd']) == 'abcd'
    assert longest(['abcd', 'abc']) == 'abcd'


def test_r1_diferenca_de_um_caractere_empate_no_limite():
    assert longest(['abc', 'xyz']) == 'abc'


def test_r1_strings_com_espacos_contam_como_caracteres():
    assert longest(['a', '   ']) == '   '
    assert longest(['   ', 'a']) == '   '


def test_r1_strings_com_espacos_empate_retorna_primeira():
    assert longest([' ', 'a']) == ' '


def test_r1_caracteres_unicode_contam_por_comprimento_de_str():
    # len() de str conta code points, não bytes.
    assert longest(['é', 'ab']) == 'ab'
    assert longest(['ab', 'é']) == 'ab'


def test_r1_caracteres_unicode_empate_retorna_primeira():
    assert longest(['é', 'ü']) == 'é'


def test_r1_strings_vazias_multiplas_retorna_primeira_vazia():
    assert longest(['', '']) == ''


def test_r1_string_vazia_perde_para_nao_vazia():
    assert longest(['', 'a']) == 'a'
    assert longest(['a', '']) == 'a'


def test_r1_muitas_strings_mesmo_tamanho_retorna_primeira():
    lista = [str(i % 10) for i in range(100)]
    assert longest(lista) == '0'


def test_r1_muitas_strings_maximo_unico_no_fim():
    lista = ['a'] * 50 + ['bbbbbbbbbb']
    assert longest(lista) == 'bbbbbbbbbb'


def test_r1_muitas_strings_maximo_unico_no_meio():
    lista = ['a'] * 20 + ['bbbbbbbb'] + ['c'] * 20
    assert longest(lista) == 'bbbbbbbb'


def test_r1_nao_modifica_lista_de_entrada():
    lista = ['a', 'bbb', 'cc']
    copia = list(lista)
    longest(lista)
    assert lista == copia


def test_r1_nao_modifica_lista_vazia():
    lista: List[str] = []
    longest(lista)
    assert lista == []


def test_r1_retorna_string_quando_entrada_nao_vazia():
    resultado = longest(['x'])
    assert isinstance(resultado, str)


def test_r1_retorna_elemento_original_da_lista():
    lista = ['abc', 'de']
    assert longest(lista) is lista[0]


def test_r1_lista_longa_de_strings_com_tamanhos_crescentes():
    lista = ['a' * i for i in range(1, 51)]
    assert longest(lista) == 'a' * 50


def test_r1_lista_longa_de_strings_com_tamanhos_decrescentes():
    lista = ['a' * i for i in range(50, 0, -1)]
    assert longest(lista) == 'a' * 50
