"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import is_sorted


def test_g1_r1():
    # [R1/normal]
    assert is_sorted([1, 2, 3, 4, 5]) == True


def test_g2_r1():
    # [R1/normal]
    assert is_sorted([1, 3, 2, 4, 5]) == False


def test_g3_r1():
    # [R1/normal]
    assert is_sorted([1, 2, 3, 4, 5, 6, 7]) == True


def test_g4_r1():
    # [R1/normal]
    assert is_sorted([1, 3, 2, 4, 5, 6, 7]) == False


def test_g5_r1():
    # [R1/normal]
    assert is_sorted([3, 2, 1]) == False


def test_g6_r1():
    # [R1/normal]
    assert is_sorted([0, 5, 10]) == True


def test_g7_r1():
    # [R1/fronteira]
    assert is_sorted([2, 1]) == False


def test_g8_r1():
    # [R1/fronteira]
    assert is_sorted([1, 2, 4, 3]) == False


def test_g9_r1():
    # [R1/fronteira]
    assert is_sorted([1, 1]) == True


def test_g10_r2():
    # [R2/normal]
    assert is_sorted([1, 2, 2, 2, 3, 4]) == False


def test_g11_r2():
    # [R2/normal]
    assert is_sorted([1, 2, 3, 3, 3, 4]) == False


def test_g12_r2():
    # [R2/fronteira]
    assert is_sorted([1, 2, 2, 3, 3, 4]) == True


def test_g13_r2():
    # [R2/fronteira]
    assert is_sorted([5, 5, 5]) == False


def test_g14_r2():
    # [R2/normal]
    assert is_sorted([1, 1, 2, 2]) == True


def test_g15_r2():
    # [R2/normal]
    assert is_sorted([0, 0, 0, 1]) == False


def test_g16_r2():
    # [R2/normal]
    assert is_sorted([4, 4, 4, 4]) == False


def test_g17_r3():
    # [R3/fronteira]
    assert is_sorted([]) == True


def test_g18_r3():
    # [R3/fronteira]
    assert is_sorted([5]) == True


def test_g19_r3():
    # [R3/fronteira]
    assert is_sorted([0]) == True
