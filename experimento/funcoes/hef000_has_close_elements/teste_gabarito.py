"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import has_close_elements


def test_g1_r1():
    # [R1/normal]
    assert has_close_elements([1.0, 2.0, 3.9, 4.0, 5.0, 2.2], 0.05) == False


def test_g2_r1():
    # [R1/normal]
    assert has_close_elements([1.0, 2.0, 5.9, 4.0, 5.0], 0.8) == False


def test_g3_r1():
    # [R1/normal]
    assert has_close_elements([1.1, 2.2, 3.1, 4.1, 5.1], 0.5) == False


def test_g4_r1():
    # [R1/normal]
    assert has_close_elements([1.0, 2.0, 3.9, 4.0, 5.0, 2.2], 0.3) == True


def test_g5_r1():
    # [R1/normal]
    assert has_close_elements([1.0, 2.0, 5.9, 4.0, 5.0], 0.95) == True


def test_g6_r1():
    # [R1/normal]
    assert has_close_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0], 0.1) == True


def test_g7_r1():
    # [R1/normal]
    assert has_close_elements([1.1, 2.2, 3.1, 4.1, 5.1], 1.0) == True
