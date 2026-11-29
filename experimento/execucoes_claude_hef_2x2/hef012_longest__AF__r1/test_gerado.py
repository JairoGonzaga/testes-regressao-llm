import pytest
from alvo import longest


# R1 — Retornar a string mais longa da lista; em caso de empate, a primeira;
#       retornar None se a lista estiver vazia.

def test_r1_lista_vazia_retorna_none():
    assert longest([]) is None


def test_r1_todas_de_mesmo_tamanho_retorna_a_primeira():
    assert longest(['a', 'b', 'c']) == 'a'


def test_r1_retorna_a_mais_longa():
    assert longest(['a', 'bb', 'ccc']) == 'ccc'


def test_r1_retorna_a_mais_longa_independente_da_posicao():
    assert longest(['ccc', 'a', 'bb']) == 'ccc'


def test_r1_empate_entre_mais_longas_retorna_a_primeira_ocorrencia():
    assert longest(['a', 'bbb', 'cc', 'ddd']) == 'bbb'


def test_r1_lista_com_um_elemento_retorna_esse_elemento():
    assert longest(['unico']) == 'unico'


def test_r1_string_vazia_com_outras_retorna_a_mais_longa():
    assert longest(['', 'a', '']) == 'a'


def test_r1_apenas_strings_vazias_retorna_a_primeira():
    assert longest(['', '']) == ''
