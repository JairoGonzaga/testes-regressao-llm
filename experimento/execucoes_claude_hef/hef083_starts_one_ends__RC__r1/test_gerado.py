import pytest
from alvo import starts_one_ends


# R1 — Para n == 1, retorna 1 (caminho do if).
def test_r1_n_igual_a_1_retorna_1():
    assert starts_one_ends(1) == 1


def test_r1_n_igual_a_1_retorna_inteiro():
    assert isinstance(starts_one_ends(1), int)


# R1 — Para n >= 2, retorna 18 * 10 ** (n - 2) (caminho do return final).
# Limite inferior do else: n == 2 -> 18 * 10**0 = 18.
def test_r1_n_igual_a_2_retorna_18():
    assert starts_one_ends(2) == 18


def test_r1_n_igual_a_3_retorna_180():
    assert starts_one_ends(3) == 18 * 10


def test_r1_n_igual_a_4_retorna_1800():
    assert starts_one_ends(4) == 18 * 100


def test_r1_n_igual_a_5_retorna_18000():
    assert starts_one_ends(5) == 18 * 1000


def test_r1_n_igual_a_10():
    assert starts_one_ends(10) == 18 * 10 ** 8


def test_r1_n_grande_20():
    assert starts_one_ends(20) == 18 * 10 ** 18


def test_r1_n_grande_50_valor_exato():
    assert starts_one_ends(50) == 18 * 10 ** 48


# R1 — Fronteira entre os dois ramos: n == 1 (if) versus n == 2 (else).
def test_r1_fronteira_1_e_2_ramos_distintos():
    assert starts_one_ends(1) == 1
    assert starts_one_ends(2) == 18
    assert starts_one_ends(1) != starts_one_ends(2)


# R1 — Padrão de crescimento: cada incremento de n multiplica o resultado por 10.
@pytest.mark.parametrize("n", [2, 3, 4, 5, 6, 7, 8])
def test_r1_multiplica_por_10_a_cada_incremento(n):
    assert starts_one_ends(n + 1) == starts_one_ends(n) * 10


# R1 — Valores de n no ramo else produzem sempre múltiplos de 18.
@pytest.mark.parametrize("n", [2, 3, 4, 5, 10])
def test_r1_ramo_else_multiplo_de_18(n):
    assert starts_one_ends(n) % 18 == 0


# R1 — Entradas inválidas: o código atual não as trata explicitamente.
# n == 0 cai no ramo else: 18 * 10 ** -2 = 0.18 (float).
def test_r1_n_igual_a_0_comportamento_atual():
    assert starts_one_ends(0) == pytest.approx(0.18)


# n negativo: 18 * 10 ** (n - 2) gera um float pequeno, sem erro.
def test_r1_n_negativo_comportamento_atual():
    assert starts_one_ends(-1) == pytest.approx(0.018)
