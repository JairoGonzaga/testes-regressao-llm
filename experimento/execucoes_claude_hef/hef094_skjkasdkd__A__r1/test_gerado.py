import pytest
from alvo import skjkasdkd


# R1 — Exemplos da docstring: retornar a soma dos dígitos do maior número primo da lista

def test_r1_exemplo_1_docstring():
    # Maior primo: 181 -> 1+8+1 = 10
    lst = [0, 3, 2, 1, 3, 5, 7, 4, 5, 5, 5, 2, 181, 32, 4, 32, 3, 2, 32, 324, 4, 3]
    assert skjkasdkd(lst) == 10


def test_r1_exemplo_2_docstring():
    # Maior primo: 4597 -> 4+5+9+7 = 25
    lst = [1, 0, 1, 8, 2, 4597, 2, 1, 3, 40, 1, 2, 1, 2, 4, 2, 5, 1]
    assert skjkasdkd(lst) == 25


def test_r1_exemplo_3_docstring():
    # Maior primo: 5107 -> 5+1+0+7 = 13
    lst = [1, 3, 1, 32, 5107, 34, 83278, 109, 163, 23, 2323, 32, 30, 1, 9, 3]
    assert skjkasdkd(lst) == 13


def test_r1_exemplo_4_docstring():
    # Maior primo: 83 -> 8+3 = 11
    lst = [0, 724, 32, 71, 99, 32, 6, 0, 5, 91, 83, 0, 5, 6]
    assert skjkasdkd(lst) == 11


def test_r1_exemplo_5_docstring():
    # Maior primo: 3 -> 3
    lst = [0, 81, 12, 3, 1, 21]
    assert skjkasdkd(lst) == 3


def test_r1_exemplo_6_docstring():
    # Maior primo: 7 -> 7
    lst = [0, 8, 1, 2, 1, 7]
    assert skjkasdkd(lst) == 7
