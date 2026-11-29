import pytest
from alvo import is_equal_to_sum_even


# R1 — n deve ser escritível como soma de exatamente 4 números pares positivos.
# Menor soma possível: 2+2+2+2 = 8. Logo, n < 8 não é possível.
# Somas de 4 pares positivos são sempre múltiplos de 2 e >= 8.


def test_r1_quatro_eh_falso():
    # Exemplo da docstring: 4 < 8, não pode ser soma de 4 pares positivos
    assert is_equal_to_sum_even(4) is False


def test_r1_seis_eh_falso():
    # Exemplo da docstring: 6 < 8
    assert is_equal_to_sum_even(6) is False


def test_r1_oito_eh_verdadeiro():
    # Exemplo da docstring: 2+2+2+2 = 8
    assert is_equal_to_sum_even(8) is True


def test_r1_fronteira_inferior_sete_eh_falso():
    # Valor imediatamente abaixo da fronteira (8)
    assert is_equal_to_sum_even(7) is False


def test_r1_fronteira_superior_nove_eh_falso():
    # Valor ímpar logo acima da fronteira: não é soma de pares
    assert is_equal_to_sum_even(9) is False


def test_r1_dez_eh_verdadeiro():
    # 2+2+2+4 = 10
    assert is_equal_to_sum_even(10) is True


def test_r1_doze_eh_verdadeiro():
    # 2+2+4+4 = 12
    assert is_equal_to_sum_even(12) is True


def test_r1_par_grande_eh_verdadeiro():
    # 2+2+2+ (n-6): qualquer par >= 8 é representável
    assert is_equal_to_sum_even(100) is True


def test_r1_impar_grande_eh_falso():
    # Ímpar nunca é soma de números pares
    assert is_equal_to_sum_even(101) is False


def test_r1_zero_eh_falso():
    # 0 < 8: impossível com positivos
    assert is_equal_to_sum_even(0) is False


def test_r1_negativo_eh_falso():
    # Negativos não podem ser soma de positivos
    assert is_equal_to_sum_even(-8) is False
