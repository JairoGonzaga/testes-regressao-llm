import pytest
from alvo import sort_even


# R1: valores nas posições pares (índices 0, 2, 4, ...) são reordenados em ordem crescente;
# valores nas posições ímpares permanecem idênticos à entrada.

def test_r1_exemplo_da_docstring_lista_impar():
    # Exemplo: [1, 2, 3] -> [1, 2, 3]
    assert sort_even([1, 2, 3]) == [1, 2, 3]


def test_r1_exemplo_da_docstring_lista_par():
    # Exemplo: [5, 6, 3, 4] -> [3, 6, 5, 4]
    assert sort_even([5, 6, 3, 4]) == [3, 6, 5, 4]


def test_r1_posicoes_pares_ordenadas_crescente():
    # Índices pares: 0, 2, 4 com valores 9, 4, 7 -> ordenados 4, 7, 9
    assert sort_even([9, 1, 4, 2, 7, 3]) == [4, 1, 7, 2, 9, 3]


def test_r1_posicoes_impares_inalteradas():
    entrada = [8, 10, 3, 20, 1, 30]
    saida = sort_even(entrada)
    # Índices ímpares (1, 3, 5) devem ser idênticos aos da entrada
    assert saida[1::2] == entrada[1::2]


def test_r1_posicoes_pares_contem_mesmos_valores_ordenados():
    entrada = [8, 10, 3, 20, 1, 30]
    saida = sort_even(entrada)
    assert saida[0::2] == sorted(entrada[0::2])


def test_r1_tamanho_da_lista_preservado():
    entrada = [5, 6, 3, 4, 2]
    assert len(sort_even(entrada)) == len(entrada)


# R1 — valores-limite (fronteiras)

def test_r1_lista_vazia():
    assert sort_even([]) == []


def test_r1_um_elemento():
    assert sort_even([7]) == [7]


def test_r1_dois_elementos_nao_reordena_impar():
    # Apenas o índice 0 é par; com um único valor par nada muda
    assert sort_even([4, 2]) == [4, 2]


def test_r1_lista_ja_ordenada_nas_pares_permanece():
    assert sort_even([1, 9, 2, 8, 3]) == [1, 9, 2, 8, 3]


def test_r1_lista_com_pares_em_ordem_decrescente():
    # Índices pares 0,2,4 com valores 5,3,1 -> 1,3,5
    assert sort_even([5, 0, 3, 0, 1]) == [1, 0, 3, 0, 5]


def test_r1_valores_repetidos_nas_posicoes_pares():
    assert sort_even([2, 1, 2, 1, 1]) == [1, 1, 2, 1, 2]


def test_r1_valores_negativos():
    assert sort_even([-1, 5, -3, 2]) == [-3, 5, -1, 2]


# R1 — entradas inválidas: a regra não define comportamento para tipos inválidos,
# portanto não há asserções sobre eles.
