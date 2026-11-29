import pytest

from alvo import largest_prime_factor


# R1 — Retorna o maior fator primo de n (n > 1, não primo).

def test_r1_exemplo_da_docstring_13195():
    # Exemplo explícito da docstring: 13195 = 5 * 7 * 13 * 29
    assert largest_prime_factor(13195) == 29


def test_r1_exemplo_da_docstring_2048():
    # Exemplo explícito da docstring: 2048 = 2^11
    assert largest_prime_factor(2048) == 2


def test_r1_composto_de_dois_primos_distintos():
    # 6 = 2 * 3 -> maior fator primo é 3
    assert largest_prime_factor(6) == 3


def test_r1_composto_com_primo_maior_no_inicio():
    # 35 = 5 * 7 -> maior fator primo é 7
    assert largest_prime_factor(35) == 7


def test_r1_potencia_de_primo_impar():
    # 27 = 3^3 -> maior fator primo é 3
    assert largest_prime_factor(27) == 3


def test_r1_potencia_de_primo_maior():
    # 49 = 7^2 -> maior fator primo é 7
    assert largest_prime_factor(49) == 7


def test_r1_menor_composto_valido():
    # Menor número composto (n > 1 e não primo): 4 = 2^2 -> 2
    assert largest_prime_factor(4) == 2


def test_r1_fator_primo_maior_aparece_por_ultimo():
    # 2 * 3 * 5 * 7 = 210 -> maior fator primo é 7
    assert largest_prime_factor(210) == 7


def test_r1_fator_primo_grande_composto_com_pequenos():
    # 2 * 1000003 -> maior fator primo é 1000003
    assert largest_prime_factor(2 * 1000003) == 1000003


def test_r1_multiplicidade_nao_altera_resultado():
    # 2 * 2 * 3 * 3 * 5 = 180 -> maior fator primo é 5
    assert largest_prime_factor(180) == 5
