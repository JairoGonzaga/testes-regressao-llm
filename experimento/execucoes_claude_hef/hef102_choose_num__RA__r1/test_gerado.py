import pytest
from alvo import choose_num


# R1 - Retorna o maior inteiro par no intervalo [x, y]; se não houver, retorna -1.


# Caminho 1: if x > y -> return -1
def test_r1_x_maior_que_y_retorna_menos_um():
    assert choose_num(13, 12) == -1


def test_r1_x_maior_que_y_por_um_retorna_menos_um():
    assert choose_num(5, 4) == -1


def test_r1_x_maior_que_y_grande_diferenca_retorna_menos_um():
    assert choose_num(100, 1) == -1


def test_r1_x_igual_y_nao_entra_no_ramo_x_maior_que_y_limite():
    # Limite de x > y: x == y não deve cair no primeiro if.
    # Como y ímpar e x == y, cai no ramo x == y -> -1.
    assert choose_num(7, 7) == -1


# Caminho 2: if y % 2 == 0 -> return y
def test_r1_y_par_no_intervalo_retorna_y():
    assert choose_num(12, 15 - 1) == 14


def test_r1_exemplo_docstring_12_15_retorna_14():
    assert choose_num(12, 15) == 14


def test_r1_y_par_igual_a_x_retorna_y():
    assert choose_num(4, 4) == 4


def test_r1_y_par_zero_retorna_zero():
    assert choose_num(0, 0) == 0


def test_r1_y_par_com_x_zero_retorna_y():
    assert choose_num(0, 10) == 10


def test_r1_y_par_negativo_retorna_y():
    assert choose_num(-10, -4) == -4


def test_r1_y_par_negativo_com_x_menor_retorna_y():
    assert choose_num(-5, -2) == -2


# Caminho 3: if x == y -> return -1 (y ímpar, x == y)
def test_r1_x_igual_y_impar_retorna_menos_um():
    assert choose_num(3, 3) == -1


def test_r1_x_igual_y_impar_um_retorna_menos_um():
    assert choose_num(1, 1) == -1


def test_r1_x_igual_y_impar_negativo_retorna_menos_um():
    assert choose_num(-3, -3) == -1


# Caminho 4: return y - 1 (y ímpar, x < y)
def test_r1_y_impar_com_x_menor_retorna_y_menos_um():
    assert choose_num(12, 13) == 12


def test_r1_y_impar_com_intervalo_amplo_retorna_y_menos_um():
    assert choose_num(1, 9) == 8


def test_r1_y_impar_x_menor_um_retorna_y_menos_um():
    assert choose_num(2, 3) == 2


def test_r1_y_impar_x_igual_y_menos_dois_retorna_y_menos_um():
    # x = y - 2: intervalo com dois inteiros, o par é y - 1.
    assert choose_num(4, 5) == 4


def test_r1_y_impar_negativo_com_x_menor_retorna_y_menos_um():
    assert choose_num(-5, -3) == -4


def test_r1_y_impar_com_x_negativo_retorna_y_menos_um():
    assert choose_num(-2, 5) == 4


# Limites dos dois lados das comparações
def test_r1_limite_x_menor_que_y_por_um_impar_retorna_y_menos_um():
    # x < y no limite inferior de diferença (um a menos)
    assert choose_num(6, 7) == 6


def test_r1_limite_x_maior_que_y_por_um_retorna_menos_um():
    assert choose_num(8, 7) == -1


def test_r1_limite_y_par_versus_impar_adjacentes():
    assert choose_num(10, 10) == 10
    assert choose_num(10, 11) == 10


def test_r1_limite_intervalo_sem_par_com_x_igual_y_impar():
    assert choose_num(9, 9) == -1


# Entradas de tipo inteiro grande
def test_r1_valores_grandes_y_par_retorna_y():
    assert choose_num(1000, 2000) == 2000


def test_r1_valores_grandes_y_impar_retorna_y_menos_um():
    assert choose_num(1000, 2001) == 2000


def test_r1_valores_grandes_x_maior_retorna_menos_um():
    assert choose_num(2001, 2000) == -1
