import pytest

from alvo import fibfib


# R1 — Casos base da recorrência
def test_r1_fibfib_0_retorna_0():
    assert fibfib(0) == 0


def test_r1_fibfib_1_retorna_0():
    assert fibfib(1) == 0


def test_r1_fibfib_2_retorna_1():
    assert fibfib(2) == 1


# R1 — Exemplos da docstring
def test_r1_exemplo_docstring_fibfib_1():
    assert fibfib(1) == 0


def test_r1_exemplo_docstring_fibfib_5():
    assert fibfib(5) == 4


def test_r1_exemplo_docstring_fibfib_8():
    assert fibfib(8) == 24


# R1 — Aplicação da recorrência fibfib(n) = fibfib(n-1) + fibfib(n-2) + fibfib(n-3)
def test_r1_recorrencia_n3():
    # fibfib(3) = fibfib(2) + fibfib(1) + fibfib(0) = 1 + 0 + 0
    assert fibfib(3) == 1


def test_r1_recorrencia_n4():
    # fibfib(4) = fibfib(3) + fibfib(2) + fibfib(1) = 1 + 1 + 0
    assert fibfib(4) == 2


def test_r1_recorrencia_n6():
    # fibfib(6) = fibfib(5) + fibfib(4) + fibfib(3) = 4 + 2 + 1
    assert fibfib(6) == 7


def test_r1_recorrencia_n7():
    # fibfib(7) = fibfib(6) + fibfib(5) + fibfib(4) = 7 + 4 + 2
    assert fibfib(7) == 13


@pytest.mark.parametrize(
    "n, esperado",
    [
        (0, 0),
        (1, 0),
        (2, 1),
        (3, 1),
        (4, 2),
        (5, 4),
        (6, 7),
        (7, 13),
        (8, 24),
    ],
)
def test_r1_sequencia_completa_sem_fronteira(n, esperado):
    assert fibfib(n) == esperado


# R1 — Eficiência: o cálculo de valores maiores deve terminar em tempo razoável
def test_r1_eficiencia_valor_grande():
    # Uma implementação ingênua exponencial não conseguiria calcular este valor em tempo razoável.
    # Verifica-se apenas que a função retorna um inteiro não negativo e que a recorrência se mantém.
    valor = fibfib(50)
    assert isinstance(valor, int)
    assert valor == fibfib(49) + fibfib(48) + fibfib(47)
