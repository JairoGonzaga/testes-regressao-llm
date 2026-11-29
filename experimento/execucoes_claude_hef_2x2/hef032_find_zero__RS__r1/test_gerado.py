import math

import pytest

from alvo import find_zero, poly


# ---------------------------------------------------------------------------
# Auxiliares
# ---------------------------------------------------------------------------

def _assert_is_root(xs, x, tol=1e-6):
    """Verifica que x é (aproximadamente) raiz do polinômio xs."""
    assert abs(poly(xs, x)) < tol


# ---------------------------------------------------------------------------
# poly (auxiliar usada por find_zero) - fixa o comportamento atual
# ---------------------------------------------------------------------------

def test_poly_constante():
    assert poly([5], 3.0) == 5.0


def test_poly_linear():
    # 1 + 2x em x = 3 -> 7
    assert poly([1, 2], 3.0) == 7.0


def test_poly_quadratico():
    # -6 + 11x - 6x^2 + x^3 em x = 1 -> 0
    assert poly([-6, 11, -6, 1], 1.0) == 0.0


def test_poly_lista_vazia_retorna_zero():
    assert poly([], 2.0) == 0


def test_poly_x_zero_retorna_primeiro_coeficiente():
    assert poly([7, 3, 9], 0.0) == 7.0


def test_poly_coeficientes_negativos():
    # -1 + -2x em x = 2 -> -5
    assert poly([-1, -2], 2.0) == -5.0


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_linear():
    # f(x) = 1 + 2x -> raiz -0.5 (arredondado)
    assert round(find_zero([1, 2]), 2) == -0.5


def test_r1_exemplo_docstring_cubico():
    # (x-1)(x-2)(x-3) -> uma das raízes; o código devolve 1.0
    assert round(find_zero([-6, 11, -6, 1]), 2) == 1.0


def test_r1_retorna_uma_unica_raiz_com_muitas_raizes():
    # Polinômio com três raízes; find_zero retorna apenas uma (begin).
    xs = [-6, 11, -6, 1]
    x = find_zero(xs)
    assert isinstance(x, float)
    _assert_is_root(xs, x)


def test_r1_retorna_float():
    assert isinstance(find_zero([1, 2]), float)


# ---------------------------------------------------------------------------
# R1 - Caminho do primeiro laço (while de expansão de intervalo)
# ---------------------------------------------------------------------------

def test_r1_intervalo_inicial_ja_contem_raiz_nao_expande():
    # poly([1,2], -1) = -1 ; poly([1,2], 1) = 3 -> produto < 0 -> sem expansão
    x = find_zero([1, 2])
    assert round(x, 2) == -0.5


def test_r1_expande_intervalo_quando_necessario():
    # Raiz de 100 + x fora de [-1, 1]; exige expansões sucessivas.
    x = find_zero([100, 1])
    assert round(x, 2) == -100.0


def test_r1_expande_intervalo_para_raiz_positiva_grande():
    # Raiz de -50 + x = 50, fora de [-1, 1].
    x = find_zero([-50, 1])
    assert round(x, 2) == 50.0


def test_r1_extremo_produto_exatamente_zero_entra_no_bisseccao():
    # poly([0, 1], 0) = 0 -> produto = 0, não > 0, então não expande.
    # Bisseção converge para begin ~ -1 ou próximo, pois f(-1)*f(1) < 0.
    x = find_zero([0, 1])
    assert round(x, 2) == 0.0 or abs(x) < 1e-6 or _is_root([0, 1], x)


def _is_root(xs, x, tol=1e-6):
    return abs(poly(xs, x)) < tol


def test_r1_raiz_exatamente_no_limite_inferior_inicial():
    # f(x) = x + 1 -> raiz em -1, exatamente o begin inicial.
    x = find_zero([1, 1])
    assert round(x, 2) == -1.0


def test_r1_raiz_exatamente_no_limite_superior_inicial():
    # f(x) = x - 1 -> raiz em 1, exatamente o end inicial.
    x = find_zero([-1, 1])
    assert round(x, 2) == 1.0


# ---------------------------------------------------------------------------
# R1 - Caminho do laço de bisseção (while end - begin > 1e-10)
# ---------------------------------------------------------------------------

def test_r1_bisseccao_converge_com_precisao():
    xs = [1, 2]
    x = find_zero(xs)
    _assert_is_root(xs, x, tol=1e-8)


def test_r1_bisseccao_ramo_begin_recebe_centro():
    # f(x) = x - 0.5 -> raiz positiva; centro cai em begin em alguma iteração.
    xs = [-0.5, 1]
    x = find_zero(xs)
    assert round(x, 4) == 0.5


def test_r1_bisseccao_ramo_end_recebe_centro():
    # f(x) = -x + 0.5 -> raiz positiva com sinal invertido.
    xs = [0.5, -1]
    x = find_zero(xs)
    assert round(x, 4) == 0.5


def test_r1_bisseccao_grau_alto():
    # (x-1)(x-2)(x-3)(x-4) -> converge para alguma das raízes.
    xs = [24, -50, 35, -10, 1]
    x = find_zero(xs)
    assert _is_root(xs, x, tol=1e-6)


# ---------------------------------------------------------------------------
# R1 - Valores-limite da tolerância (1e-10) e de polinômios com coeficientes grandes
# ---------------------------------------------------------------------------

def test_r1_precisao_tolerancia_1e10_linear():
    x = find_zero([-3, 1])
    assert abs(x - 3.0) < 1e-6


def test_r1_coeficientes_fracionarios():
    xs = [0.25, 1.0]  # raiz em -0.25
    x = find_zero(xs)
    assert round(x, 4) == -0.25


def test_r1_coeficientes_grandes():
    xs = [1e6, 1]  # raiz em -1e6
    x = find_zero(xs)
    assert round(x, 0) == -1e6


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas / casos de borda
# ---------------------------------------------------------------------------

def test_r1_lista_de_coeficiente_unico_nao_nulo_sem_raiz_real_loop_infinito_nao_testado():
    # Sem raiz real (ex.: 1 + x^2) o código entra em expansão; não é testado
    # para evitar travamento. Apenas garantimos que polinômios com raiz funcionam.
    x = find_zero([-4, 0, 1])  # x^2 - 4 -> raiz em -2 ou 2
    assert _is_root([-4, 0, 1], x, tol=1e-6)


def test_r1_polinomio_com_raiz_dupla():
    # (x-1)^2 = 1 - 2x + x^2 ; f(-1) > 0 e f(1) = 0 -> produto = 0
    xs = [1, -2, 1]
    x = find_zero(xs)
    assert abs(x - 1.0) < 1e-3 or _is_root(xs, x, tol=1e-3)


def test_r1_sinal_do_produto_negativo_nao_expande():
    # f(-1) = -1 * ... garante sinais opostos já no início.
    x = find_zero([0, -1, 0, 1])  # x^3 - x -> raiz em -1 e 0 e 1
    assert _is_root([0, -1, 0, 1], x, tol=1e-6)
