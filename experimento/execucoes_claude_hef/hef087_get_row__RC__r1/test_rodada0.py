import pytest
from alvo import get_row


# R1 — Retorna coordenadas (linha, coluna) de todas as ocorrências de x,
# ordenadas por linha ascendente e, dentro da linha, por coluna descendente.


def test_r1_exemplo_da_docstring_primeiro():
    lst = [
        [1, 2, 3, 4, 5, 6],
        [1, 2, 3, 4, 1, 6],
        [1, 2, 3, 4, 5, 1],
    ]
    assert get_row(lst, 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert get_row([], 1) == []


def test_r1_linhas_irregulares_com_linha_vazia():
    assert get_row([[], [1], [1, 2, 3]], 3) == [(2, 2)]


# R1 — caminho: valor não encontrado


def test_r1_valor_ausente_retorna_lista_vazia():
    lst = [[1, 2], [3, 4]]
    assert get_row(lst, 99) == []


def test_r1_todas_linhas_vazias_retorna_lista_vazia():
    assert get_row([[], [], []], 1) == []


# R1 — ordenação: linhas ascendentes


def test_r1_ordenacao_linhas_ascendente_mesmo_valor_em_todas():
    lst = [[7], [7], [7]]
    assert get_row(lst, 7) == [(0, 0), (1, 0), (2, 0)]


def test_r1_ordenacao_linhas_ascendente_mesmo_valor_em_todas_ordem_invertida():
    lst = [[0, 5], [5], [0, 0, 5]]
    assert get_row(lst, 5) == [(0, 1), (1, 0), (2, 2)]


# R1 — ordenação: colunas descendentes dentro da linha


def test_r1_colunas_descendentes_dentro_da_mesma_linha():
    lst = [[2, 2, 2, 2]]
    assert get_row(lst, 2) == [(0, 3), (0, 2), (0, 1), (0, 0)]


def test_r1_colunas_descendentes_com_valores_intercalados():
    lst = [[1, 0, 1, 0, 1]]
    assert get_row(lst, 1) == [(0, 4), (0, 2), (0, 0)]


# R1 — limites: elemento único na matriz


def test_r1_elemento_unico_encontrado():
    assert get_row([[5]], 5) == [(0, 0)]


def test_r1_elemento_unico_nao_encontrado():
    assert get_row([[5]], 4) == []


# R1 — limites: primeira e última posição


def test_r1_primeira_posicao_da_matriz():
    lst = [[9, 0], [0, 0]]
    assert get_row(lst, 9) == [(0, 0)]


def test_r1_ultima_posicao_da_matriz():
    lst = [[0, 0], [0, 9]]
    assert get_row(lst, 9) == [(1, 1)]


# R1 — limites de comparação: valores próximos ao alvo não devem casar


def test_r1_nao_confunde_valor_vizinho_maior():
    lst = [[1, 2, 3]]
    assert get_row(lst, 2) == [(0, 1)]


def test_r1_nao_confunde_valor_vizinho_menor():
    lst = [[0, 1, 2]]
    assert get_row(lst, 1) == [(0, 1)]


# R1 — tipos: zero e negativos são tratados como valores comuns


def test_r1_zero_como_valor_procurado():
    lst = [[0, 1], [0, 0]]
    assert get_row(lst, 0) == [(0, 0), (1, 1), (1, 0)]


def test_r1_inteiro_negativo_como_valor_procurado():
    lst = [[-1, 1], [-1]]
    assert get_row(lst, -1) == [(0, 0), (1, 0)]


# R1 — matriz com muitas linhas, múltiplas ocorrências por linha


def test_r1_multiplas_ocorrencias_em_varias_linhas():
    lst = [
        [4, 4, 0],
        [0, 4],
        [4],
        [],
        [0, 0, 4, 0, 4],
    ]
    assert get_row(lst, 4) == [
        (0, 1), (0, 0),
        (1, 1),
        (2, 0),
        (4, 4), (4, 2),
    ]


# R1 — entrada com linhas vazias intercaladas


def test_r1_linhas_vazias_intercaladas_nao_geram_coordenadas():
    lst = [[], [3], [], [3, 3], []]
    assert get_row(lst, 3) == [(1, 0), (3, 1), (3, 0)]


# R1 — tipos de valor não inteiros (comparação por igualdade)


def test_r1_string_nao_casa_com_inteiro():
    lst = [["1", 1]]
    assert get_row(lst, 1) == [(0, 1)]


def test_r1_float_igual_a_inteiro_casa_por_igualdade():
    lst = [[1.0, 2]]
    assert get_row(lst, 1) == [(0, 0)]


def test_r1_none_como_valor_procurado():
    lst = [[None, 1], [None]]
    assert get_row(lst, None) == [(0, 0), (1, 0)]


# R1 — entrada inválida: lst não é uma lista de listas


def test_r1_lst_nao_iteravel_levanta_erro():
    with pytest.raises(TypeError):
        get_row(None, 1)


def test_r1_linha_nao_sequencia_levanta_erro():
    with pytest.raises(TypeError):
        get_row([1, 2, 3], 1)
