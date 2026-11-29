"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import smallest_change


def test_g1_r1():
    # [R1/normal]
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1


def test_g2_r1():
    # [R1/normal]
    assert smallest_change([1, 4, 4, 2]) == 1


def test_g3_r1():
    # [R1/normal]
    assert smallest_change([1, 2, 3, 2, 1]) == 0


def test_g4_r1():
    # [R1/normal]
    assert smallest_change([3, 1, 1, 3]) == 0


def test_g5_r1():
    # [R1/normal]
    assert smallest_change([1, 2, 3, 5, 4, 7, 9, 6]) == 4


def test_g6_r1():
    # [R1/normal]
    assert smallest_change([1, 4, 2]) == 1


def test_g7_r1():
    # [R1/normal]
    assert smallest_change([1]) == 0


def test_g8_r1():
    # [R1/normal]
    assert smallest_change([0, 1]) == 1
