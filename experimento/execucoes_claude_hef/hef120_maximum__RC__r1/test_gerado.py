import pytest
from alvo import maximum


# R1 — Retorna uma lista ordenada crescentemente com os k maiores valores de arr.

def test_r1_exemplo_1_docstring():
    assert maximum([-3, -4, 5], 3) == [-4, -3, 5]


def test_r1_exemplo_2_docstring_valores_repetidos():
    assert maximum([4, -4, 4], 2) == [4, 4]


def test_r1_exemplo_3_docstring_k_igual_a_1():
    assert maximum([-3, 2, 1, 2, -1, -2, 1], 1) == [2]


def test_r1_resultado_tem_tamanho_k():
    arr = [5, 1, 4, 2, 3]
    for k in range(0, len(arr) + 1):
        assert len(maximum(list(arr), k)) == k


def test_r1_resultado_ordenado_crescentemente():
    assert maximum([10, -5, 3, 7, 0, 2], 4) == [2, 3, 7, 10]


def test_r1_resultado_contem_os_k_maiores():
    assert maximum([9, 1, 8, 2, 7, 3], 3) == [7, 8, 9]


def test_r1_elementos_negativos_quando_sao_os_maiores():
    assert maximum([-10, -20, -30, -5], 2) == [-10, -5]


def test_r1_todos_iguais():
    assert maximum([7, 7, 7, 7], 3) == [7, 7, 7]


# R1 (limites de k) — 0 <= k <= len(arr)

def test_r1_limite_inferior_k_zero_retorna_lista_vazia():
    assert maximum([1, 2, 3], 0) == []


def test_r1_limite_superior_k_igual_ao_tamanho_retorna_array_ordenado():
    assert maximum([3, 1, 2], 3) == [1, 2, 3]


def test_r1_k_um_menos_que_tamanho():
    assert maximum([3, 1, 2], 2) == [2, 3]


def test_r1_k_um_maior_que_zero():
    assert maximum([3, 1, 2], 1) == [3]


def test_r1_array_com_um_elemento_k_um():
    assert maximum([42], 1) == [42]


def test_r1_array_com_um_elemento_k_zero():
    assert maximum([42], 0) == []


# Caminho do if k == 0 (ramo verdadeiro e falso)

def test_r1_caminho_if_k_zero_verdadeiro_nao_ordena_nem_fatia():
    assert maximum([5, 4, 3], 0) == []


def test_r1_caminho_if_k_diferente_de_zero_falso():
    assert maximum([5, 4, 3], 2) == [4, 5]


# Limites de valor dos elementos — [-1000, 1000]

def test_r1_valores_nos_limites_do_intervalo():
    assert maximum([-1000, 1000, 0], 2) == [0, 1000]


def test_r1_valores_minimos_e_maximos_k_1():
    assert maximum([-1000, 1000], 1) == [1000]


def test_r1_valores_minimos_k_todos():
    assert maximum([-1000, 1000], 2) == [-1000, 1000]


# Limites de tamanho do array — [1, 1000]

def test_r1_array_tamanho_maximo_1000():
    arr = list(range(1000))
    assert maximum(list(arr), 3) == [997, 998, 999]


def test_r1_array_tamanho_maximo_1000_k_zero():
    arr = list(range(1000))
    assert maximum(list(arr), 0) == []


def test_r1_array_tamanho_maximo_1000_k_total():
    arr = list(range(1000, 0, -1))
    assert maximum(list(arr), 1000) == list(range(1, 1001))


# Comportamento de mutação de arr (efeito colateral atual: arr.sort())

def test_r1_efeito_colateral_arr_fica_ordenado_apos_chamada():
    arr = [3, 1, 2]
    maximum(arr, 2)
    assert arr == [1, 2, 3]




# Entradas inválidas — fora de 0 <= k <= len(arr)

def test_r1_k_negativo_retorna_lista_vazia_pela_fatia_atual():
    # arr[-k:] com k negativo gera fatia de índice positivo: arr[-(-1):] == arr[1:]
    assert maximum([3, 1, 2], -1) == [2, 3]


def test_r1_k_maior_que_tamanho_retorna_array_inteiro_ordenado():
    assert maximum([3, 1, 2], 10) == [1, 2, 3]


def test_r1_array_vazio_com_k_zero():
    assert maximum([], 0) == []


def test_r1_array_vazio_com_k_positivo_retorna_vazio():
    assert maximum([], 1) == []


def test_r1_entrada_nao_lista_levanta_erro():
    with pytest.raises(AttributeError):
        maximum((3, 1, 2), 2)
