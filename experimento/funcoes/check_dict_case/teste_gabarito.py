"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import check_dict_case


def test_g1_r1():
    # [R1/normal]
    assert check_dict_case({'p': 'pineapple', 'b': 'banana'}) == True


def test_g2_r1():
    # [R1/normal]
    assert check_dict_case({'fruit': 'Orange', 'taste': 'Sweet'}) == True


def test_g3_r1():
    # [R1/normal]
    assert check_dict_case({'a1': 1, 'b2': 2}) == True


def test_g4_r1():
    # [R1/fronteira]
    assert check_dict_case({'a': 1}) == True


def test_g5_r2():
    # [R2/normal]
    assert check_dict_case({'STATE': 'NC', 'ZIP': '12345'}) == True


def test_g6_r2():
    # [R2/fronteira]
    assert check_dict_case({'A': 1}) == True


def test_g7_r2():
    # [R2/normal]
    assert check_dict_case({'AB': 1, 'C': 2, 'D1': 3}) == True


def test_g8_r3():
    # [R3/invalida]
    assert check_dict_case({'p': 'pineapple', 5: 'banana', 'a': 'apple'}) == False


def test_g9_r3():
    # [R3/invalida]
    assert check_dict_case({1: 'a'}) == False


def test_g10_r3():
    # [R3/invalida]
    assert check_dict_case({'a': 1, 'b': 2, 3: 3}) == False


def test_g11_r4():
    # [R4/normal]
    assert check_dict_case({'p': 'pineapple', 'A': 'banana', 'B': 'banana'}) == False


def test_g12_r4():
    # [R4/normal]
    assert check_dict_case({'Name': 'John', 'Age': '36', 'City': 'Houston'}) == False


def test_g13_r4():
    # [R4/normal]
    assert check_dict_case({'a': 1, 'b': 2, 'C': 3}) == False


def test_g14_r4():
    # [R4/normal]
    assert check_dict_case({'A': 1, 'B': 2, 'c': 3}) == False


def test_g15_r4():
    # [R4/fronteira]
    assert check_dict_case({'123': 1}) == False


def test_g16_r4():
    # [R4/normal]
    assert check_dict_case({'a': 1, '12': 2}) == False


def test_g17_r5():
    # [R5/fronteira]
    assert check_dict_case({}) == False
