"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import numerical_letter_grade


def test_g1_r1():
    # [R1/normal]
    assert numerical_letter_grade([4.0, 3, 1.7, 2, 3.5]) == ['A+', 'B', 'C-', 'C', 'A-']


def test_g2_r1():
    # [R1/fronteira]
    assert numerical_letter_grade([]) == []


def test_g3_r1():
    # [R1/normal]
    assert numerical_letter_grade([1, 0.3, 1.5, 2.8, 3.3]) == ['D', 'D-', 'C-', 'B', 'B+']


def test_g4_r2():
    # [R2/fronteira]
    assert numerical_letter_grade([4.0]) == ['A+']


def test_g5_r2():
    # [R2/fronteira]
    assert numerical_letter_grade([4]) == ['A+']


def test_g6_r3():
    # [R3/normal]
    assert numerical_letter_grade([1.2]) == ['D+']


def test_g7_r3():
    # [R3/normal]
    assert numerical_letter_grade([0.5]) == ['D-']


def test_g8_r3():
    # [R3/normal]
    assert numerical_letter_grade([3.9]) == ['A']


def test_g9_r3():
    # [R3/fronteira]
    assert numerical_letter_grade([3.7, 3.3, 3.0, 2.7, 2.3, 2.0, 1.7, 1.3, 1.0, 0.7]) == ['A-', 'B+', 'B', 'B-', 'C+', 'C', 'C-', 'D+', 'D', 'D-']


def test_g10_r3():
    # [R3/fronteira]
    assert numerical_letter_grade([3.8, 3.4, 3.1, 2.8, 2.4, 2.1, 1.8, 1.4, 1.1, 0.8, 0.1]) == ['A', 'A-', 'B+', 'B', 'B-', 'C+', 'C', 'C-', 'D+', 'D', 'D-']


def test_g11_r3():
    # [R3/fronteira]
    assert numerical_letter_grade([3.99]) == ['A']


def test_g12_r4():
    # [R4/fronteira]
    assert numerical_letter_grade([0.0]) == ['E']


def test_g13_r4():
    # [R4/normal]
    assert numerical_letter_grade([0, 0.7]) == ['E', 'D-']
