"""Testes de regressão para sum_to_n.

Fixam o comportamento atual (correto e em produção) da função sum_to_n,
que soma os inteiros de 1 a n usando sum(range(n + 1)).
"""

import pytest

from alvo import sum_to_n


# R1 — Exemplos da docstring


def test_r1_exemplo_docstring_30():
    assert sum_to_n(30) == 465


def test_r1_exemplo_docstring_100():
    assert sum_to_n(100) == 5050


def test_r1_exemplo_docstring_5():
    assert sum_to_n(5) == 15


def test_r1_exemplo_docstring_10():
    assert sum_to_n(10) == 55


def test_r1_exemplo_docstring_1():
    assert sum_to_n(1) == 1


# R1 — Valores-limite e casos de borda


def test_r1_limite_n_zero_retorna_zero():
    # range(1) = [0] -> soma 0
    assert sum_to_n(0) == 0


def test_r1_limite_n_dois():
    assert sum_to_n(2) == 3


def test_r1_limite_n_tres():
    assert sum_to_n(3) == 6


def test_r1_valor_grande_1000():
    assert sum_to_n(1000) == 500500


def test_r1_valor_grande_10000():
    assert sum_to_n(10000) == 50005000


def test_r1_resultado_e_inteiro():
    resultado = sum_to_n(10)
    assert isinstance(resultado, int)


def test_r1_crescimento_monotono():
    # Para n >= 0 o resultado cresce estritamente com n
    valores = [sum_to_n(i) for i in range(0, 20)]
    assert all(b > a for a, b in zip(valores, valores[1:])) or valores[0] == valores[1] == 0
    assert valores == sorted(valores)


def test_r1_identidade_gauss():
    # Fórmula n*(n+1)/2 coincide com o comportamento atual para n >= 0
    for n in range(0, 50):
        assert sum_to_n(n) == n * (n + 1) // 2


# R1 — Entradas inválidas (comportamento atual)


def test_r1_negativo_retorna_zero():
    # range(n + 1) com n + 1 <= 0 é vazio -> soma 0
    assert sum_to_n(-1) == 0


def test_r1_negativo_grande_retorna_zero():
    assert sum_to_n(-100) == 0


def test_r1_limite_menos_dois_retorna_zero():
    assert sum_to_n(-2) == 0


def test_r1_entrada_float_levanta_typeerror():
    # range() não aceita float
    with pytest.raises(TypeError):
        sum_to_n(3.0)


def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        sum_to_n(None)


def test_r1_entrada_string_levanta_typeerror():
    with pytest.raises(TypeError):
        sum_to_n("10")
