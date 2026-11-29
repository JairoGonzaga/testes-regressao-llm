"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import will_it_fly


def test_g1_r1():
    # [R1/normal]
    assert will_it_fly([3, 2, 3], 9) == True


def test_g2_r1():
    # [R1/normal]
    assert will_it_fly([1, 2], 5) == False


def test_g3_r1():
    # [R1/normal]
    assert will_it_fly([1, 2, 3], 6) == False


def test_g4_r1():
    # [R1/normal]
    assert will_it_fly([3], 5) == True


def test_g5_r1():
    # [R1/normal]
    assert will_it_fly([3, 2, 3], 1) == False


def test_g6_r1():
    # [R1/normal]
    assert will_it_fly([5], 5) == True
