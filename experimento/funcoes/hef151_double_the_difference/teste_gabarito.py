"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import double_the_difference


def test_g1_r1():
    # [R1/normal]
    assert double_the_difference([5, 4]) == 25


def test_g2_r1():
    # [R1/normal]
    assert double_the_difference([-1, -2, 8]) == 0


def test_g3_r1():
    # [R1/normal]
    assert double_the_difference([]) == 0


def test_g4_r1():
    # [R1/normal]
    assert double_the_difference([0.1, 0.2, 0.3]) == 0


def test_g5_r1():
    # [R1/normal]
    assert double_the_difference([-10, -20, -30]) == 0


def test_g6_r1():
    # [R1/normal]
    assert double_the_difference([0.2, 3, 5]) == 34


def test_g7_r1():
    # [R1/normal]
    assert double_the_difference([-99, -97, -95, -93, -91, -89, -87, -85, -83, -81, -79, -77, -75, -73, -71, -69, -67, -65, -63, -61, -59, -57, -55, -53, -51, -49, -47, -45, -43, -41, -39, -37, -35, -33, -31, -29, -27, -25, -23, -21, -19, -17, -15, -13, -11, -9, -7, -5, -3, -1, 1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35, 37, 39, 41, 43, 45, 47, 49, 51, 53, 55, 57, 59, 61, 63, 65, 67, 69, 71, 73, 75, 77, 79, 81, 83, 85, 87, 89, 91, 93, 95, 97, 99]) == 166650
