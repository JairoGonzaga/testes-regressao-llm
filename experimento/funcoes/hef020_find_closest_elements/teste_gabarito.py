"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import find_closest_elements


def test_g1_r1():
    # [R1/normal]
    assert find_closest_elements([1.0, 2.0, 3.9, 4.0, 5.0, 2.2]) == (3.9, 4.0)


def test_g2_r1():
    # [R1/normal]
    assert find_closest_elements([1.0, 2.0, 5.9, 4.0, 5.0]) == (5.0, 5.9)


def test_g3_r1():
    # [R1/normal]
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.2]) == (2.0, 2.2)


def test_g4_r1():
    # [R1/normal]
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0]) == (2.0, 2.0)


def test_g5_r1():
    # [R1/normal]
    assert find_closest_elements([1.1, 2.2, 3.1, 4.1, 5.1]) == (2.2, 3.1)
