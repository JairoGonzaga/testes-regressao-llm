import pytest
from alvo import prod_signs


# R1 - Soma dos módulos multiplicada pelo produto dos sinais (1, -1, 0)

def test_r1_exemplo_docstring_com_sinal_negativo():
    # [1, 2, 2, -4]: magnitudes somam 9, produto dos sinais = -1 -> -9
    assert prod_signs([1, 2, 2, -4]) == -9


def test_r1_exemplo_docstring_com_zero():
    # Há um zero, então o produto dos sinais é 0 -> resultado 0
    assert prod_signs([0, 1]) == 0


def test_r1_array_vazio_retorna_none():
    assert prod_signs([]) is None


def test_r1_todos_positivos_produto_sinais_um():
    # magnitudes 1+2+3 = 6; produto dos sinais = 1
    assert prod_signs([1, 2, 3]) == 6


def test_r1_numero_par_de_negativos_produto_sinais_positivo():
    # magnitudes 1+2 = 3; dois negativos -> produto dos sinais = 1
    assert prod_signs([-1, -2]) == 3


def test_r1_numero_impar_de_negativos_produto_sinais_negativo():
    # magnitudes 1+2+3 = 6; três negativos -> produto dos sinais = -1
    assert prod_signs([-1, -2, -3]) == -6


def test_r1_apenas_zero_retorna_zero():
    assert prod_signs([0]) == 0


def test_r1_multiplos_zeros_retornam_zero():
    assert prod_signs([0, 0, 5, -3]) == 0


def test_r1_elemento_unico_positivo():
    assert prod_signs([7]) == 7


def test_r1_elemento_unico_negativo():
    # magnitude 7, sinal -1 -> -7
    assert prod_signs([-7]) == -7


def test_r1_misturando_positivos_e_negativos_com_um_negativo():
    # magnitudes 5+3+2 = 10; um negativo -> -10
    assert prod_signs([5, -3, 2]) == -10
