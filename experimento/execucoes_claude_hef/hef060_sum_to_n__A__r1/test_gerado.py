import pytest

from alvo import sum_to_n


# R1 — sum_to_n soma os números de 1 até n (inclusive).

@pytest.mark.parametrize(
    "n, esperado",
    [
        (30, 465),
        (100, 5050),
        (5, 15),
        (10, 55),
    ],
)
def test_r1_exemplos_da_docstring(n, esperado):
    assert sum_to_n(n) == esperado


def test_r1_valor_limite_inferior_n_igual_a_1():
    # Fronteira inferior da faixa de números somados: apenas o próprio 1.
    assert sum_to_n(1) == 1


def test_r1_n_igual_a_2_soma_1_e_2():
    # Primeiro caso após a fronteira, para validar a progressão da soma.
    assert sum_to_n(2) == 3


def test_r1_resultado_e_inteiro():
    assert isinstance(sum_to_n(10), int)


def test_r1_consistencia_com_formula_da_soma_aritmetica():
    # Verificação de consistência: a soma de 1 a n equivale a n*(n+1)/2.
    for n in range(1, 51):
        assert sum_to_n(n) == n * (n + 1) // 2
