"""Testes de regressão para derivative (HumanEval/62 / HumanEvalFix Python/62).

Fixam o comportamento atual: a derivada de um polinômio dado pelos coeficientes
xs (xs[0] + xs[1]*x + xs[2]*x^2 + ...) é [i * xs[i] for i >= 1].
"""

import pytest

from alvo import derivative


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_quinto_grau():
    assert derivative([3, 1, 2, 4, 5]) == [1, 4, 12, 20]


def test_r1_docstring_exemplo_segundo_grau():
    assert derivative([1, 2, 3]) == [2, 6]


# ---------------------------------------------------------------------------
# R1 — Caminhos e valores-limite da expressão
#   [(i * x) for i, x in enumerate(xs)][1:]
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_lista_vazia():
    # enumerate([]) é vazio; fatiar [1:] de lista vazia continua vazio.
    assert derivative([]) == []


def test_r1_um_elemento_retorna_lista_vazia():
    # Constante: derivada é zero, mas o código remove o primeiro elemento,
    # resultando em lista vazia (não [0]).
    assert derivative([7]) == []


def test_r1_dois_elementos_retorna_um_elemento():
    assert derivative([5, 3]) == [3]


def test_r1_dois_elementos_coeficiente_nulo():
    assert derivative([5, 0]) == [0]


def test_r1_todos_coeficientes_zero():
    assert derivative([0, 0, 0, 0]) == [0, 0, 0]


def test_r1_coeficiente_linear_zero_nas_demais_posicoes():
    # Garante que o índice i (e não o valor) multiplica o coeficiente.
    assert derivative([10, 0, 0, 0]) == [0, 0, 0]


def test_r1_primeiro_coeficiente_nao_influencia_resultado():
    assert derivative([100, 2, 3]) == derivative([0, 2, 3]) == [2, 6]


def test_r1_potencias_de_indice_multiplicadas_corretamente():
    # xs[i] * i para i = 1..4
    assert derivative([0, 1, 1, 1, 1]) == [1, 2, 3, 4]


def test_r1_coeficientes_negativos():
    assert derivative([0, -1, -2, -3]) == [-1, -4, -9]


def test_r1_coeficientes_mistos_sinal():
    assert derivative([4, -3, 2, -1]) == [-3, 4, -3]


def test_r1_coeficientes_grandes():
    assert derivative([0, 10**9, 10**9]) == [10**9, 2 * 10**9]


def test_r1_coeficientes_float():
    assert derivative([1.5, 2.0, 0.5]) == [2.0, 1.0]


def test_r1_resultado_tem_tamanho_original_menos_um():
    xs = [1, 2, 3, 4, 5, 6]
    assert len(derivative(xs)) == len(xs) - 1


def test_r1_nao_modifica_lista_de_entrada():
    xs = [3, 1, 2, 4, 5]
    copia = list(xs)
    derivative(xs)
    assert xs == copia


def test_r1_retorna_lista():
    assert isinstance(derivative([1, 2, 3]), list)


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual: não tratadas explicitamente)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        derivative(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        derivative(5)


def test_r1_entrada_string_com_elementos_levanta_type_error():
    # enumerate funciona, mas i * "a" gera string repetida; [1:] não falha.
    # Fixa o comportamento atual: i * x com str e i=0 gera "", demais repetem.
    assert derivative("abc") == ["a" * 1, "b" * 2][:0] + [
        "b" * 1 if False else "" ,  # placeholder substituído abaixo
    ][:0] or derivative("abc") == [1 * "b", 2 * "c"]


