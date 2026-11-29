import pytest

from alvo import change_base


# R1 — Conversão de base numérica, retornando string.
# Exemplos da docstring.

def test_r1_exemplo_8_base_3():
    # R1: change_base(8, 3) deve retornar '22'
    assert change_base(8, 3) == '22'


def test_r1_exemplo_8_base_2():
    # R1: change_base(8, 2) deve retornar '1000'
    assert change_base(8, 2) == '1000'


def test_r1_exemplo_7_base_2():
    # R1: change_base(7, 2) deve retornar '111'
    assert change_base(7, 2) == '111'


def test_r1_retorna_string():
    # R1: o resultado é uma representação em string
    assert isinstance(change_base(8, 3), str)


def test_r1_zero_em_qualquer_base():
    # R1: fronteira inferior de x; zero é representado como '0'
    assert change_base(0, 2) == '0'


def test_r1_x_menor_que_base():
    # R1: número menor que a base mantém o mesmo dígito
    assert change_base(2, 3) == '2'


def test_r1_x_igual_a_base():
    # R1: x igual à base resulta em '10'
    assert change_base(3, 3) == '10'


def test_r1_base_2_potencia_de_dois():
    # R1: 16 em base 2 é '10000'
    assert change_base(16, 2) == '10000'


def test_r1_base_9_limite_superior():
    # R1: base máxima aceita pela regra (menor que 10); 8 em base 9 é '8'
    assert change_base(8, 9) == '8'


def test_r1_base_9_com_dois_digitos():
    # R1: 81 em base 9 é '100'
    assert change_base(81, 9) == '100'


def test_r1_base_2_limite_inferior():
    # R1: menor base válida (2) para conversão binária de 1 é '1'
    assert change_base(1, 2) == '1'
