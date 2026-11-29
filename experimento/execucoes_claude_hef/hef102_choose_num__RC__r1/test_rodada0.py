import pytest
from alvo import choose_num


# R1 — Retorna o maior inteiro par em [x, y] (inclusive); caso não exista, retorna -1.


# Exemplos da docstring
def test_r1_exemplo_docstring_retorna_14():
    assert choose_num(12, 15) == 14


def test_r1_exemplo_docstring_x_maior_que_y_retorna_menos_1():
    assert choose_num(13, 12) == -1


# Caminho: x > y -> -1
def test_r1_x_maior_que_y_retorna_menos_1():
    assert choose_num(5, 3) == -1


def test_r1_x_maior_que_y_por_um_retorna_menos_1():
    assert choose_num(4, 3) == -1


def test_r1_x_maior_que_y_com_y_par_retorna_menos_1():
    # y é par, mas x > y tem prioridade
    assert choose_num(10, 8) == -1


def test_r1_x_maior_que_y_ambos_pares_retorna_menos_1():
    assert choose_num(14, 12) == -1


# Caminho: x <= y e y par -> y
def test_r1_y_par_igual_a_x_retorna_y():
    assert choose_num(4, 4) == 4


def test_r1_y_par_maior_que_x_retorna_y():
    assert choose_num(3, 6) == 6


def test_r1_y_par_intervalo_amplo_retorna_y():
    assert choose_num(1, 10) == 10


def test_r1_y_zero_par_retorna_zero():
    assert choose_num(0, 0) == 0


def test_r1_y_zero_com_x_negativo_retorna_zero():
    assert choose_num(-4, 0) == 0


def test_r1_y_par_negativo_retorna_y():
    assert choose_num(-6, -4) == -4


def test_r1_y_par_grande_retorna_y():
    assert choose_num(1, 1000000) == 1000000


def test_r1_y_par_com_x_igual_a_y_menos_dois_retorna_y():
    assert choose_num(6, 8) == 8


# Caminho: x <= y, y ímpar, x == y -> -1
def test_r1_y_impar_igual_a_x_retorna_menos_1():
    assert choose_num(3, 3) == -1


def test_r1_um_igual_a_um_retorna_menos_1():
    assert choose_num(1, 1) == -1


def test_r1_negativo_impar_igual_a_x_retorna_menos_1():
    assert choose_num(-3, -3) == -1


# Caminho: x <= y, y ímpar, x < y -> y - 1
def test_r1_y_impar_maior_que_x_retorna_y_menos_1():
    assert choose_num(12, 15) == 14


def test_r1_y_impar_com_x_um_abaixo_retorna_y_menos_1():
    assert choose_num(4, 5) == 4


def test_r1_y_impar_com_x_igual_a_y_menos_dois_retorna_y_menos_1():
    # x = y - 2 é par; ainda assim o resultado é y - 1
    assert choose_num(3, 5) == 4


def test_r1_y_impar_com_intervalo_amplo_retorna_y_menos_1():
    assert choose_num(1, 9) == 8


def test_r1_y_um_com_x_zero_retorna_zero():
    assert choose_num(0, 1) == 0


def test_r1_y_impar_negativo_com_x_menor_retorna_y_menos_1():
    # y = -3 (ímpar), x = -5 < y -> y - 1 = -4
    assert choose_num(-5, -3) == -4


def test_r1_y_impar_negativo_com_x_igual_a_y_menos_1_retorna_y_menos_1():
    # y = -3, x = -4 -> -4
    assert choose_num(-4, -3) == -4


def test_r1_y_impar_grande_retorna_y_menos_1():
    assert choose_num(2, 999999) == 999998


# Valores-limite de x em relação a y
def test_r1_limite_x_igual_y_par_retorna_y():
    assert choose_num(8, 8) == 8


def test_r1_limite_x_igual_y_impar_retorna_menos_1():
    assert choose_num(7, 7) == -1


def test_r1_limite_x_um_abaixo_de_y_par_retorna_y():
    assert choose_num(7, 8) == 8


def test_r1_limite_x_um_abaixo_de_y_impar_retorna_y_menos_1():
    assert choose_num(6, 7) == 6


def test_r1_limite_x_um_acima_de_y_retorna_menos_1():
    assert choose_num(9, 8) == -1


# Entradas de borda com zero e negativos
def test_r1_ambos_zero_retorna_zero():
    assert choose_num(0, 0) == 0


def test_r1_x_negativo_y_zero_retorna_zero():
    assert choose_num(-1, 0) == 0


def test_r1_x_zero_y_negativo_retorna_menos_1():
    assert choose_num(0, -1) == -1


def test_r1_ambos_negativos_com_x_maior_retorna_menos_1():
    assert choose_num(-2, -4) == -1


def test_r1_intervalo_negativo_que_cruza_zero_retorna_y_menos_1_quando_impar():
    assert choose_num(-3, -1) == -2


def test_r1_y_impar_negativo_sem_par_no_intervalo_retorna_y_menos_1():
    assert choose_num(-3, -1) == -2
