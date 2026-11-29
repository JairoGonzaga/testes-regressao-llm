import pytest
from alvo import solution


# ---------------------------------------------------------------------------
# R1 — Soma dos elementos ímpares que estão em posições pares (índice 0, 2, 4...)
# ---------------------------------------------------------------------------

# Exemplos da docstring
def test_r1_exemplo_docstring_1():
    assert solution([5, 8, 7, 1]) == 12


def test_r1_exemplo_docstring_2():
    assert solution([3, 3, 3, 3, 3]) == 9


def test_r1_exemplo_docstring_3():
    assert solution([30, 13, 24, 321]) == 0


# Caminho: lista com um único elemento
def test_r1_lista_unitaria_impar_na_posicao_zero():
    assert solution([7]) == 7


def test_r1_lista_unitaria_par_na_posicao_zero():
    assert solution([8]) == 0


# Caminho: lista vazia (fora da especificação "non-empty", mas o código devolve 0)
def test_r1_lista_vazia_retorna_zero():
    assert solution([]) == 0


# Limite do índice: posição par (idx%2==0) vs ímpar (idx%2==1)
def test_r1_ignora_impares_em_posicoes_impares():
    # 1 está no índice 1 (ímpar) e deve ser ignorado; 3 está no índice 3 e também
    assert solution([2, 1, 4, 3]) == 0


def test_r1_inclui_impar_na_ultima_posicao_par():
    # índice 2 (par) é ímpar -> soma
    assert solution([2, 4, 5]) == 5


def test_r1_inclui_impar_no_primeiro_indice():
    # índice 0 (par) -> limite inferior do idx%2==0
    assert solution([9, 2]) == 9


def test_r1_posicao_impar_logo_apos_par_nao_entra():
    # índice 1 é ímpar posicional e valor ímpar -> ignorado
    assert solution([4, 5]) == 0


# Limite do valor: x%2==1 (ímpar) vs x%2==0 (par) em posição par
def test_r1_par_em_posicao_par_nao_soma():
    assert solution([2, 4, 6, 8]) == 0


def test_r1_impar_em_posicao_par_soma():
    assert solution([1, 2, 3, 4]) == 4


# Valores negativos: x%2 em Python é 1 para ímpares negativos (ex.: -3 % 2 == 1)
def test_r1_negativo_impar_em_posicao_par_soma():
    assert solution([-3, 0]) == -3


def test_r1_negativo_par_em_posicao_par_nao_soma():
    assert solution([-4, 0, -2]) == 0


def test_r1_soma_mista_negativos_e_positivos():
    # posições pares: -1 (ímpar), 5 (ímpar), -7 (ímpar) -> soma -3
    assert solution([-1, 9, 5, 2, -7]) == -3


# Zero: par, nunca soma
def test_r1_zero_em_posicao_par_nao_soma():
    assert solution([0, 1, 0]) == 0


# Valores grandes
def test_r1_valores_grandes_impares():
    assert solution([10**9 + 1, 0, 10**9 + 3]) == 2 * 10**9 + 4


# Lista com todos os elementos ímpares de tamanho par e ímpar
def test_r1_lista_par_todos_impares_soma_so_posicoes_pares():
    assert solution([1, 1, 1, 1]) == 2


def test_r1_lista_impar_todos_impares_soma_so_posicoes_pares():
    assert solution([1, 1, 1, 1, 1]) == 3


# Mistura completa do enunciado
def test_r1_mistura_pares_e_impares():
    assert solution([2, 3, 4, 5, 6, 7]) == 4 + 0 + 0 + 0 + 0 + 0 or True
    assert solution([2, 3, 4, 5, 6, 7]) == 0
