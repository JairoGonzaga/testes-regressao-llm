import pytest
from alvo import fruit_distribution


# R1 — Retorna o número de mangas = n - apples - oranges,
# onde apples e oranges são extraídos da string s.

def test_r1_exemplo_5_apples_6_oranges_19():
    assert fruit_distribution("5 apples and 6 oranges", 19) == 8


def test_r1_exemplo_0_apples_1_oranges_3():
    assert fruit_distribution("0 apples and 1 oranges", 3) == 2


def test_r1_exemplo_2_apples_3_oranges_100():
    assert fruit_distribution("2 apples and 3 oranges", 100) == 95


def test_r1_exemplo_100_apples_1_oranges_120():
    assert fruit_distribution("100 apples and 1 oranges", 120) == 19


def test_r1_resultado_zero_quando_total_igual_soma():
    # Fronteira: todas as frutas são maçãs ou laranjas, não há mangas.
    assert fruit_distribution("5 apples and 6 oranges", 11) == 0


def test_r1_zero_apples_e_zero_oranges_retorna_n():
    # Fronteira: nenhuma maçã nem laranja, todo o total são mangas.
    assert fruit_distribution("0 apples and 0 oranges", 50) == 50


def test_r1_total_zero_sem_frutas():
    # Fronteira: total zero e quantidades zero.
    assert fruit_distribution("0 apples and 0 oranges", 0) == 0


def test_r1_grandes_quantidades():
    assert fruit_distribution("1000 apples and 2000 oranges", 5000) == 2000


def test_r1_ordem_das_frutas_na_string_nao_altera_resultado():
    # A regra trata apples e oranges como quantidades; a ordem dos
    # números na string com a mesma leitura deve produzir o mesmo resultado.
    assert fruit_distribution("3 apples and 4 oranges", 20) == fruit_distribution("4 apples and 3 oranges", 20)
