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


# Caminho: lista com um único elemento (índice 0, par)
def test_r1_elemento_unico_impar_na_posicao_par():
    assert solution([7]) == 7


def test_r1_elemento_unico_par_na_posicao_par():
    assert solution([8]) == 0


# Caminho: lista vazia (entrada tratada pelo laço, retorna soma vazia = 0)
def test_r1_lista_vazia_retorna_zero():
    assert solution([]) == 0


# Caminho: ímpar em posição ímpar é ignorado (idx%2==0 falso)
def test_r1_impar_em_posicao_impar_e_ignorado():
    assert solution([2, 3]) == 0


def test_r1_somente_posicoes_impares_impares_retorna_zero():
    assert solution([2, 5, 4, 7, 6, 9]) == 0


# Caminho: par em posição par é ignorado (x%2==1 falso)
def test_r1_par_em_posicao_par_e_ignorado():
    assert solution([2, 4, 6, 8]) == 0


# Caminho: ambas as condições verdadeiras e falsas misturadas
def test_r1_mistura_de_pares_e_impares_em_posicoes_pares_e_impares():
    # índices: 0->1 (ímpar, par-pos) soma; 1->2 ignora; 2->3 soma; 3->4 ignora; 4->5 soma
    assert solution([1, 2, 3, 4, 5]) == 9


# Valores-limite do módulo: 0 é par, 1 é ímpar
def test_r1_limite_zero_na_posicao_par_nao_soma():
    assert solution([0, 1]) == 0


def test_r1_limite_um_na_posicao_par_soma():
    assert solution([1, 0]) == 1


# Valores negativos: x % 2 == 1 para negativos ímpares em Python é -1, portanto
# a condição x%2==1 é FALSA para ímpares negativos -> são ignorados pelo código atual
def test_r1_negativo_impar_em_posicao_par_e_ignorado_pelo_codigo_atual():
    assert solution([-3, 2]) == 0


def test_r1_negativo_par_em_posicao_par_e_ignorado():
    assert solution([-4, 1]) == 0


def test_r1_negativos_mistura_retorna_zero_pelo_comportamento_atual():
    assert solution([-1, -2, -3, -4, -5]) == 0


# Valores grandes
def test_r1_valores_grandes_impares_em_posicoes_pares():
    assert solution([10**9 + 1, 0, 10**9 + 3]) == 2 * 10**9 + 4


# Ordem: somente o índice importa, não o valor da posição anterior
def test_r1_ordem_dos_elementos_altera_resultado():
    assert solution([1, 3, 5]) == 6
    assert solution([3, 1, 5]) == 8


# Repetições
def test_r1_todos_iguais_impares():
    assert solution([7, 7, 7, 7]) == 14


# Tipos não inteiros: o código não os trata explicitamente; fixa o comportamento
def test_r1_float_impar_em_posicao_par_nao_e_somado_pois_resto_nao_e_1():
    # 3.0 % 2 == 1.0, que é igual a 1 -> entra na soma
    assert solution([3.0, 2]) == 3.0


def test_r1_float_nao_inteiro_em_posicao_par_ignorado():
    # 3.5 % 2 == 1.5 != 1 -> ignorado
    assert solution([3.5]) == 0
