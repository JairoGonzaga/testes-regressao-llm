"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import sum_product


def test_g1_r1():
    # [R1/normal]
    assert sum_product([]) == (0, 1)


def test_g2_r1():
    # [R1/normal]
    assert sum_product([1, 1, 1]) == (3, 1)


def test_g3_r1():
    # [R1/normal]
    assert sum_product([3, 5, 7]) == (15, 105)


def test_g4_r1():
    # [R1/normal]
    assert sum_product([10]) == (10, 10)


def test_g5_r1():
    # [R1/normal]
    assert sum_product([100, 0]) == (100, 0)
