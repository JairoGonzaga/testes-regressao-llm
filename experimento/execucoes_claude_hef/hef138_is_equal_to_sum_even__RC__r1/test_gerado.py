import pytest
from alvo import is_equal_to_sum_even


# R1 - Regra: n deve ser par E n >= 8 para retornar True.
# Comportamento atual: return n % 2 == 0 and n >= 8


# ---------- Exemplos da docstring ----------

def test_r1_exemplo_4_retorna_false():
    assert is_equal_to_sum_even(4) is False


def test_r1_exemplo_6_retorna_false():
    assert is_equal_to_sum_even(6) is False


def test_r1_exemplo_8_retorna_true():
    assert is_equal_to_sum_even(8) is True


# ---------- Valores-limite do ramo n >= 8 ----------

def test_r1_limite_inferior_par_7_impar_retorna_false():
    # 7 é ímpar e está abaixo do limite
    assert is_equal_to_sum_even(7) is False


def test_r1_limite_par_logo_abaixo_de_8_retorna_false():
    assert is_equal_to_sum_even(6) is False


def test_r1_limite_exato_8_retorna_true():
    assert is_equal_to_sum_even(8) is True


def test_r1_logo_acima_do_limite_par_10_retorna_true():
    assert is_equal_to_sum_even(10) is True


# ---------- Valores-limite do ramo n % 2 == 0 ----------

def test_r1_impar_logo_acima_do_limite_9_retorna_false():
    # 9 >= 8 mas é ímpar: o primeiro operando é falso
    assert is_equal_to_sum_even(9) is False


def test_r1_impar_grande_11_retorna_false():
    assert is_equal_to_sum_even(11) is False


def test_r1_par_grande_100_retorna_true():
    assert is_equal_to_sum_even(100) is True


# ---------- Zero e negativos ----------

def test_r1_zero_retorna_false():
    # 0 é par, mas 0 < 8
    assert is_equal_to_sum_even(0) is False


def test_r1_negativo_par_retorna_false():
    # -2 é par, mas não >= 8
    assert is_equal_to_sum_even(-2) is False


def test_r1_negativo_impar_retorna_false():
    assert is_equal_to_sum_even(-3) is False


def test_r1_negativo_grande_par_retorna_false():
    assert is_equal_to_sum_even(-8) is False


# ---------- Ímpares pequenos ----------

def test_r1_impar_1_retorna_false():
    assert is_equal_to_sum_even(1) is False


def test_r1_impar_3_retorna_false():
    assert is_equal_to_sum_even(3) is False


def test_r1_impar_5_retorna_false():
    assert is_equal_to_sum_even(5) is False


# ---------- Tipos de retorno ----------

def test_r1_retorno_e_booleano_para_par_valido():
    assert isinstance(is_equal_to_sum_even(12), bool)


def test_r1_retorno_e_booleano_para_impar():
    assert isinstance(is_equal_to_sum_even(13), bool)
