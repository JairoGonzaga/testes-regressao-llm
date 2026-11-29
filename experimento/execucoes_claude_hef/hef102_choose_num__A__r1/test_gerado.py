import pytest
from alvo import choose_num


# R1 — Retorna o maior inteiro par no intervalo [x, y] (inclusive); se não houver, retorna -1.

def test_r1_exemplo_docstring_retorna_14():
    # Exemplo explícito da docstring: choose_num(12, 15) = 14
    assert choose_num(12, 15) == 14


def test_r1_exemplo_docstring_intervalo_invertido_retorna_menos_um():
    # Exemplo explícito da docstring: choose_num(13, 12) = -1
    assert choose_num(13, 12) == -1


def test_r1_retorna_maior_par_quando_extremo_superior_eh_par():
    # y é par e pertence ao intervalo, deve ser o resultado
    assert choose_num(3, 8) == 8


def test_r1_retorna_maior_par_quando_extremo_superior_eh_impar():
    # y é ímpar; o maior par no intervalo é y - 1
    assert choose_num(3, 9) == 8


def test_r1_intervalo_com_um_unico_par_retorna_esse_par():
    # Intervalo [4, 5] contém apenas o par 4
    assert choose_num(4, 5) == 4


def test_r1_intervalo_sem_pares_retorna_menos_um():
    # Intervalo [7, 7]: único número é ímpar
    assert choose_num(7, 7) == -1


def test_r1_limite_inferior_igual_superior_par_retorna_o_proprio_valor():
    # Intervalo degenerado [6, 6]: o próprio 6 é par e está no intervalo (inclusive)
    assert choose_num(6, 6) == 6


def test_r1_limites_inclusivos_superior_par_eh_incluido():
    # Confirma que y é incluído quando é par
    assert choose_num(10, 14) == 14


def test_r1_limites_inclusivos_inferior_par_eh_considerado():
    # Intervalo [2, 3]: o único par é o limite inferior 2
    assert choose_num(2, 3) == 2


def test_r1_intervalo_de_dois_impares_consecutivos_sem_par_retorna_menos_um():
    # [5, 5] não contém pares
    assert choose_num(5, 5) == -1


def test_r1_intervalo_de_um_impar_seguido_de_par_retorna_o_par():
    # [9, 10]: o maior par no intervalo é 10
    assert choose_num(9, 10) == 10


def test_r1_x_maior_que_y_retorna_menos_um():
    # Intervalo vazio quando x > y
    assert choose_num(20, 10) == -1


def test_r1_x_maior_que_y_mesmo_com_pares_retorna_menos_um():
    # Mesmo que existissem pares entre os valores, x > y não define intervalo válido
    assert choose_num(15, 12) == -1
