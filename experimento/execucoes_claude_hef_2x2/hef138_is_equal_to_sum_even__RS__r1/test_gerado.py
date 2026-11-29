import pytest
from alvo import is_equal_to_sum_even


# R1 — Avalia se n pode ser escrito como soma de exatamente 4 números pares positivos.
# Implementação atual: return n % 2 == 0 and n >= 8


# Exemplos da docstring

def test_r1_exemplo_4_retorna_false():
    assert is_equal_to_sum_even(4) is False


def test_r1_exemplo_6_retorna_false():
    assert is_equal_to_sum_even(6) is False


def test_r1_exemplo_8_retorna_true():
    assert is_equal_to_sum_even(8) is True


# Valores-limite do ramo "n >= 8" (lado inferior e superior)

@pytest.mark.parametrize("n", [0, 1, 2, 3, 4, 5, 6])
def test_r1_par_abaixo_do_limite_retorna_false(n):
    # n par mas menor que 8: primeira condição verdadeira, segunda falsa
    assert n % 2 == 0
    assert is_equal_to_sum_even(n) is False


def test_r1_limite_7_impar_abaixo_do_limite_retorna_false():
    # n ímpar e menor que 8: ambas as condições falham em pontos diferentes
    assert is_equal_to_sum_even(7) is False


@pytest.mark.parametrize("n", [8, 10, 12, 100, 1000])
def test_r1_pares_a_partir_do_limite_retornam_true(n):
    # n par e >= 8: ambas as condições verdadeiras
    assert is_equal_to_sum_even(n) is True


# Caminho "n % 2 != 0" (ímpar), independentemente de ser maior ou igual a 8

@pytest.mark.parametrize("n", [9, 11, 13, 15, 101, 999])
def test_r1_impar_maior_ou_igual_8_retorna_false(n):
    # Primeira condição falha: curto-circuito do 'and'
    assert is_equal_to_sum_even(n) is False


@pytest.mark.parametrize("n", [-1, -3, -7, -8])
def test_r1_impar_ou_negativo_retorna_false(n):
    assert is_equal_to_sum_even(n) is False


# Caminho "n >= 8" falso com n par (negativos e zero)

@pytest.mark.parametrize("n", [-2, -4, -6, -8, -100])
def test_r1_par_negativo_retorna_false(n):
    # n % 2 == 0 é verdadeiro em Python para negativos pares, mas n >= 8 é falso
    assert is_equal_to_sum_even(n) is False


def test_r1_zero_retorna_false():
    assert is_equal_to_sum_even(0) is False


# Tipos de entrada: o código não valida tipos; fixa o comportamento atual

def test_r1_float_par_maior_ou_igual_8_retorna_true():
    # 8.0 % 2 == 0.0 é truthy e 8.0 >= 8 é True
    assert is_equal_to_sum_even(8.0) is True


def test_r1_float_nao_inteiro_retorna_false():
    # 8.5 % 2 != 0
    assert is_equal_to_sum_even(8.5) is False


def test_r1_float_par_abaixo_do_limite_retorna_false():
    assert is_equal_to_sum_even(6.0) is False


def test_r1_bool_true_retorna_false():
    # True == 1 (ímpar) e 1 < 8
    assert is_equal_to_sum_even(True) is False


def test_r1_bool_false_retorna_false():
    # False == 0 (par), mas 0 < 8
    assert is_equal_to_sum_even(False) is False


def test_r1_none_levanta_type_error():
    # None % 2 não é suportado
    with pytest.raises(TypeError):
        is_equal_to_sum_even(None)


def test_r1_string_levanta_type_error():
    with pytest.raises(TypeError):
        is_equal_to_sum_even("8")
