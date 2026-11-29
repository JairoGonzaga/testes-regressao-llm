import pytest
from alvo import get_row


# R1 — Retorna coordenadas (linha, coluna) de todas as ocorrências de x,
# ordenadas por linha ascendente e, dentro da linha, por coluna descendente.

def test_r1_exemplo_docstring_principal():
    lst = [
        [1, 2, 3, 4, 5, 6],
        [1, 2, 3, 4, 1, 6],
        [1, 2, 3, 4, 5, 1],
    ]
    assert get_row(lst, 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert get_row([], 1) == []


def test_r1_linhas_vazias_e_valor_em_linha_irregular():
    assert get_row([[], [1], [1, 2, 3]], 3) == [(2, 2)]


# R1 — caminho: valor ausente em lista não vazia

def test_r1_valor_ausente_retorna_lista_vazia():
    lst = [[1, 2], [3, 4]]
    assert get_row(lst, 99) == []


# R1 — caminho: laço externo sem iterações (lst vazia) vs. laço interno vazio

def test_r1_todas_as_linhas_vazias_retorna_lista_vazia():
    assert get_row([[], [], []], 1) == []


def test_r1_lista_vazia_com_qualquer_x_retorna_lista_vazia():
    assert get_row([], 0) == []


# R1 — comparação lst[i][j] == x: ocorrência única

def test_r1_uma_unica_ocorrencia():
    assert get_row([[5]], 5) == [(0, 0)]


# R1 — ordenação por linha ascendente (chave primária)

def test_r1_ordenacao_por_linha_ascendente_entre_linhas():
    lst = [
        [7],
        [7],
        [7],
    ]
    assert get_row(lst, 7) == [(0, 0), (1, 0), (2, 0)]


def test_r1_ordenacao_por_linha_mesmo_com_valores_fora_de_ordem_na_entrada():
    lst = [
        [0, 1],
        [1, 0],
        [0, 1],
    ]
    assert get_row(lst, 1) == [(0, 1), (1, 0), (2, 1)]


# R1 — ordenação por coluna descendente dentro da linha (chave secundária)

def test_r1_ordenacao_colunas_descendentes_dentro_da_linha():
    lst = [[1, 1, 1, 1]]
    assert get_row(lst, 1) == [(0, 3), (0, 2), (0, 1), (0, 0)]


def test_r1_ordenacao_colunas_descendentes_com_ocorrencias_nao_contiguas():
    lst = [[2, 1, 2, 1, 2]]
    assert get_row(lst, 2) == [(0, 4), (0, 2), (0, 0)]


# R1 — limites de índice: primeira e última posição

def test_r1_primeira_e_ultima_posicao_da_matriz():
    lst = [
        [9, 0, 0],
        [0, 0, 9],
    ]
    assert get_row(lst, 9) == [(0, 0), (1, 2)]


def test_r1_primeira_coluna_e_ultima_coluna_da_mesma_linha():
    lst = [[4, 0, 4]]
    assert get_row(lst, 4) == [(0, 2), (0, 0)]


# R1 — comparação de igualdade: valores vizinhos não casam

def test_r1_valores_vizinhos_nao_sao_incluidos():
    lst = [[0, 1, 2]]
    assert get_row(lst, 1) == [(0, 1)]


# R1 — tipos: igualdade com x de tipo diferente (Python ==)

def test_r1_igualdade_int_com_float_equivalente_casa():
    lst = [[1, 2.0, 3]]
    assert get_row(lst, 2) == [(0, 1)]


def test_r1_string_nao_casa_com_inteiro():
    lst = [["1", 1]]
    assert get_row(lst, 1) == [(0, 1)]


# R1 — valores negativos e zero como x

def test_r1_zero_como_valor_procurado():
    lst = [[0, 1, 0]]
    assert get_row(lst, 0) == [(0, 2), (0, 0)]


def test_r1_negativo_como_valor_procurado():
    lst = [[-1, 1], [-1]]
    assert get_row(lst, -1) == [(0, 0), (1, 0)]


# R1 — linhas de tamanhos diferentes com ocorrências em várias linhas

def test_r1_linhas_de_tamanhos_diferentes_multiplas_ocorrencias():
    lst = [
        [3],
        [3, 3],
        [],
        [3, 0, 3],
    ]
    assert get_row(lst, 3) == [
        (0, 0),
        (1, 1),
        (1, 0),
        (3, 2),
        (3, 0),
    ]


# R1 — caso em que o valor não aparece em nenhuma linha não vazia

def test_r1_valor_ausente_em_matriz_irregular():
    lst = [[], [1], [2, 3]]
    assert get_row(lst, 4) == []


# R1 — valores None como elemento e como x

def test_r1_none_como_valor_procurado():
    lst = [[None, 1], [None]]
    assert get_row(lst, None) == [(0, 0), (1, 0)]


# R1 — entradas inválidas: x não iterável não é tratado; lst não sequência gera erro

def test_r1_lst_none_levanta_type_error():
    with pytest.raises(TypeError):
        get_row(None, 1)


def test_r1_linha_nao_sequencia_levanta_type_error():
    with pytest.raises(TypeError):
        get_row([1, 2], 1)


def test_r1_lst_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        get_row(5, 1)


# R1 — tupla externa como entrada equivalente a lista

def test_r1_tupla_de_listas_funciona_como_entrada():
    lst = ([1, 2], [2])
    assert get_row(lst, 2) == [(0, 1), (1, 0)]
