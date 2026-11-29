import pytest
from alvo import get_row


# R1 — Encontrar todas as ocorrências de x como coordenadas (linha, coluna),
# ordenadas por linha crescente e, dentro de cada linha, por coluna decrescente.

def test_r1_exemplo_da_docstring_matriz_irregular():
    lst = [
        [1, 2, 3, 4, 5, 6],
        [1, 2, 3, 4, 1, 6],
        [1, 2, 3, 4, 5, 1],
    ]
    assert get_row(lst, 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert get_row([], 1) == []


def test_r1_linhas_vazias_e_de_tamanhos_diferentes():
    assert get_row([[], [1], [1, 2, 3]], 3) == [(2, 2)]


def test_r1_valor_nao_encontrado_retorna_lista_vazia():
    lst = [[1, 2], [3, 4]]
    assert get_row(lst, 99) == []


def test_r1_todas_as_linhas_vazias_retorna_lista_vazia():
    assert get_row([[], [], []], 1) == []


def test_r1_ocorrencia_unica_na_primeira_coluna():
    assert get_row([[5, 1]], 5) == [(0, 0)]


def test_r1_ocorrencia_unica_na_ultima_coluna():
    assert get_row([[5, 1]], 1) == [(0, 1)]


def test_r1_ordenacao_por_linha_crescente_entre_linhas():
    lst = [
        [7],
        [7],
        [7],
    ]
    assert get_row(lst, 7) == [(0, 0), (1, 0), (2, 0)]


def test_r1_ordenacao_colunas_decrescente_dentro_da_linha():
    lst = [[1, 1, 1]]
    assert get_row(lst, 1) == [(0, 2), (0, 1), (0, 0)]


def test_r1_ordenacao_combinada_linhas_crescente_colunas_decrescente():
    lst = [
        [2, 0, 2],
        [0, 2],
        [2],
    ]
    assert get_row(lst, 2) == [(0, 2), (0, 0), (1, 1), (2, 0)]


def test_r1_valor_zero_como_alvo():
    lst = [[0, 1], [1, 0]]
    assert get_row(lst, 0) == [(1, 1), (0, 0)]


def test_r1_valor_negativo_como_alvo():
    lst = [[-1, 2], [3, -1]]
    assert get_row(lst, -1) == [(1, 1), (0, 0)]


def test_r1_lista_com_uma_unica_linha_vazia():
    assert get_row([[]], 1) == []
