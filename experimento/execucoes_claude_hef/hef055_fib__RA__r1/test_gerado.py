"""Testes de regressão para fib.

Fixam o comportamento atual de `alvo.fib` (referência HumanEvalFix Python/55).
Cobrem R1 (docstring) e todos os caminhos do código:
- if n == 0 (verdadeiro e falso)
- if n == 1 (verdadeiro e falso)
- retorno recursivo fib(n - 1) + fib(n - 2)
"""

import pytest

from alvo import fib


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_fib_10_retorna_55():
    assert fib(10) == 55


def test_r1_docstring_exemplo_fib_1_retorna_1():
    assert fib(1) == 1


def test_r1_docstring_exemplo_fib_8_retorna_21():
    assert fib(8) == 21


# ---------------------------------------------------------------------------
# R1 — Caminho `if n == 0` (verdadeiro): caso base 0
# ---------------------------------------------------------------------------

def test_r1_caminho_if_n_igual_0_retorna_0():
    assert fib(0) == 0


def test_r1_caminho_if_n_igual_0_retorna_inteiro():
    resultado = fib(0)
    assert isinstance(resultado, int)
    assert not isinstance(resultado, bool)


# ---------------------------------------------------------------------------
# R1 — Caminho `if n == 0` (falso) e `if n == 1` (verdadeiro): caso base 1
# ---------------------------------------------------------------------------

def test_r1_caminho_if_n_igual_1_retorna_1():
    assert fib(1) == 1


def test_r1_caminho_if_n_igual_1_retorna_inteiro():
    resultado = fib(1)
    assert isinstance(resultado, int)
    assert not isinstance(resultado, bool)


# ---------------------------------------------------------------------------
# R1 — Caminho `if n == 1` (falso): retorno recursivo fib(n-1) + fib(n-2)
# ---------------------------------------------------------------------------

def test_r1_recursao_n_2_retorna_1():
    # fib(1) + fib(0) = 1 + 0
    assert fib(2) == 1


def test_r1_recursao_n_3_retorna_2():
    # fib(2) + fib(1) = 1 + 1
    assert fib(3) == 2


def test_r1_recursao_n_4_retorna_3():
    assert fib(4) == 3


def test_r1_recursao_n_5_retorna_5():
    assert fib(5) == 5


def test_r1_recursao_n_6_retorna_8():
    assert fib(6) == 8


def test_r1_recursao_n_7_retorna_13():
    assert fib(7) == 13


def test_r1_recursao_n_9_retorna_34():
    assert fib(9) == 34


def test_r1_recursao_n_11_retorna_89():
    assert fib(11) == 89


def test_r1_recursao_n_12_retorna_144():
    assert fib(12) == 144


def test_r1_recursao_n_15_retorna_610():
    assert fib(15) == 610


def test_r1_recursao_n_20_retorna_6765():
    assert fib(20) == 6765


# ---------------------------------------------------------------------------
# R1 — Valores-limite ao redor dos casos base (0 e 1)
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_n_menos_1_nao_tem_caso_base_e_recursao_nao_termina():
    # Comportamento atual: n negativo não é tratado pelo código; a recursão
    # nunca atinge 0 ou 1 e termina em RecursionError.
    with pytest.raises(RecursionError):
        fib(-1)


def test_r1_limite_logo_abaixo_de_0_n_menos_2_gera_recursion_error():
    with pytest.raises(RecursionError):
        fib(-2)


def test_r1_limite_na_fronteira_entre_0_e_1_sequencia_consecutiva():
    # Garante que 0 -> 1 -> 1 -> 2 seguem o mesmo padrão da recursão
    assert [fib(0), fib(1), fib(2)] == [0, 1, 1]


# ---------------------------------------------------------------------------
# R1 — Sequência completa dos primeiros termos (fixa o padrão recursivo)
# ---------------------------------------------------------------------------

def test_r1_sequencia_dos_primeiros_10_termos():
    esperado = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    assert [fib(n) for n in range(10)] == esperado


def test_r1_identidade_recursiva_fib_n_igual_soma_dos_dois_anteriores():
    for n in range(2, 15):
        assert fib(n) == fib(n - 1) + fib(n - 2)


# ---------------------------------------------------------------------------
# R1 — Tipo de retorno (comportamento atual devolve int)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("n", [0, 1, 2, 5, 10])
def test_r1_tipo_retorno_e_int(n):
    resultado = fib(n)
    assert isinstance(resultado, int)
    assert not isinstance(resultado, bool)
