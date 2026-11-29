import pytest
from alvo import solution


# R1 — Soma dos elementos ímpares que estão em posições pares (índices 0, 2, 4, ...)

def test_r1_exemplo_1_soma_posicoes_pares_impares():
    # [5, 8, 7, 1]: índice 0 -> 5 (ímpar), índice 2 -> 7 (ímpar) => 12
    assert solution([5, 8, 7, 1]) == 12


def test_r1_exemplo_2_todos_impares_em_posicoes_pares():
    # [3, 3, 3, 3, 3]: índices 0, 2, 4 -> 3 + 3 + 3 = 9
    assert solution([3, 3, 3, 3, 3]) == 9


def test_r1_exemplo_3_nenhum_impar_em_posicao_par():
    # [30, 13, 24, 321]: índice 0 -> 30 (par), índice 2 -> 24 (par) => 0
    assert solution([30, 13, 24, 321]) == 0


def test_r1_elemento_unico_impar_retorna_o_proprio_valor():
    # Lista não vazia com um único elemento ímpar na posição 0
    assert solution([7]) == 7


def test_r1_elemento_unico_par_retorna_zero():
    # Lista não vazia com um único elemento par na posição 0
    assert solution([4]) == 0


def test_r1_impares_em_posicoes_ímpares_sao_ignorados():
    # Ímpares apenas nos índices 1 e 3 não devem ser somados
    assert solution([2, 5, 4, 7]) == 0


def test_r1_somente_posicoes_pares_sao_consideradas():
    # Índices pares: 0 -> 1 (ímpar), 2 -> 3 (ímpar), 4 -> 6 (par, ignorado)
    # Índices ímpares: 1 -> 9, 3 -> 9 (ignorados)
    assert solution([1, 9, 3, 9, 6]) == 4


def test_r1_negativos_impares_em_posicao_par_sao_somados():
    # -3 (ímpar) no índice 0 e -5 (ímpar) no índice 2 => -8
    assert solution([-3, 2, -5, 4]) == -8


def test_r1_zero_em_posicao_par_nao_contribui():
    # 0 é par; índice 2 com 1 (ímpar) => 1
    assert solution([0, 3, 1]) == 1


def test_r1_lista_com_dois_elementos_considera_apenas_primeiro():
    # Índice 0 -> 5 (ímpar); índice 1 é posição ímpar, ignorado => 5
    assert solution([5, 5]) == 5


def test_r1_valores_grandes_impares_em_posicoes_pares():
    assert solution([1001, 0, 999]) == 2000


def test_r1_lista_longa_alternada():
    # Índices pares: 1, 3, 5, 7, 9 (todos ímpares) => 5 valores de 1 = 5
    lst = [1, 2] * 5
    assert solution(lst) == 5
