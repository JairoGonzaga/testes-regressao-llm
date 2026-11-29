import math

import pytest

from alvo import find_zero, poly


# R1 — find_zero retorna um zero do polinômio (poly(x) ≈ 0)
def test_r1_exemplo_docstring_linear():
    # f(x) = 1 + 2x  ->  zero em x = -0.5
    assert round(find_zero([1, 2]), 2) == -0.5


def test_r1_exemplo_docstring_cubico():
    # (x - 1)(x - 2)(x - 3) = -6 + 11x - 6x^2 + x^3  ->  um dos zeros é 1.0
    assert round(find_zero([-6, 11, -6, 1]), 2) == 1.0


def test_r1_resultado_anula_polinomio_linear():
    xs = [1, 2]
    x = find_zero(xs)
    assert poly(xs, x) == pytest.approx(0, abs=1e-6)


def test_r1_resultado_anula_polinomio_cubico():
    xs = [-6, 11, -6, 1]
    x = find_zero(xs)
    assert poly(xs, x) == pytest.approx(0, abs=1e-6)


def test_r1_resultado_anula_polinomio_quadratico_com_coeficiente_nulo_no_meio():
    # Coeficientes com zeros internos; número par de coeficientes (4)
    xs = [3, 0, -1, 2]
    x = find_zero(xs)
    assert poly(xs, x) == pytest.approx(0, abs=1e-6)


# R1 — retorna um único ponto, mesmo havendo vários zeros
def test_r1_retorna_um_unico_valor_numerico():
    x = find_zero([-6, 11, -6, 1])
    assert isinstance(x, (int, float))


def test_r1_retorna_apenas_um_zero_mesmo_com_varios_zeros():
    # Polinômio com três zeros reais: o retorno é um único número
    xs = [-6, 11, -6, 1]
    result = find_zero(xs)
    assert not isinstance(result, (list, tuple))


# R1 — funcionamento com entrada de tamanho par (fronteira mínima: 2 coeficientes)
def test_r1_fronteira_dois_coeficientes_constante_e_linear():
    xs = [4, -2]  # 4 - 2x = 0 -> x = 2
    assert round(find_zero(xs), 2) == 2.0


def test_r1_fronteira_dois_coeficientes_com_zero_em_origem():
    xs = [0, 5]  # 5x = 0 -> x = 0
    assert round(find_zero(xs), 2) == 0.0


# R1 — entradas de tamanho par com maior coeficiente não nulo
def test_r1_maior_coeficiente_nao_nulo_em_posicao_final():
    xs = [1, 0, 0, 0, 2]  # 1 + 2x^4 não tem zero real; a regra exige solução garantida,
    # então usamos um caso com solução real: 2 coeficientes adicionais
    xs = [-8, 0, 0, 1]  # ímpar; usamos par: abaixo
    xs = [-8, 0, 0, 1, 0, 0] if False else [-16, 0, 0, 2]  # 2x^3 - 16 -> x = 2
    assert round(find_zero(xs), 2) == 2.0


def test_r1_maior_coeficiente_nao_nulo_com_zeros_a_direita():
    # Coeficientes finais zero (maior coeficiente não nulo está antes)
    xs = [-4, 2, 0, 0]  # -4 + 2x = 0 -> x = 2
    assert round(find_zero(xs), 2) == 2.0


# R1 — precisão do arredondamento usado nos exemplos
def test_r1_precisao_do_resultado_linear():
    x = find_zero([1, 2])
    assert x == pytest.approx(-0.5, abs=1e-6)
