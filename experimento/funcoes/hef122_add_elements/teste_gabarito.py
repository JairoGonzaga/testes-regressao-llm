"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import add_elements


def test_g1_r1():
    # [R1/normal]
    assert add_elements([1, -2, -3, 41, 57, 76, 87, 88, 99], 3) == -4


def test_g2_r1():
    # [R1/normal]
    assert add_elements([111, 121, 3, 4000, 5, 6], 2) == 0


def test_g3_r1():
    # [R1/normal]
    assert add_elements([11, 21, 3, 90, 5, 6, 7, 8, 9], 4) == 125


def test_g4_r1():
    # [R1/normal]
    assert add_elements([111, 21, 3, 4000, 5, 6, 7, 8, 9], 4) == 24


def test_g5_r1():
    # [R1/normal]
    assert add_elements([1], 1) == 1
