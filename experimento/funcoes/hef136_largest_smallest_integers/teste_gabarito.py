"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import largest_smallest_integers


def test_g1_r1():
    # [R1/normal]
    assert largest_smallest_integers([2, 4, 1, 3, 5, 7]) == (None, 1)


def test_g2_r1():
    # [R1/normal]
    assert largest_smallest_integers([2, 4, 1, 3, 5, 7, 0]) == (None, 1)


def test_g3_r1():
    # [R1/normal]
    assert largest_smallest_integers([1, 3, 2, 4, 5, 6, -2]) == (-2, 1)


def test_g4_r1():
    # [R1/normal]
    assert largest_smallest_integers([4, 5, 3, 6, 2, 7, -7]) == (-7, 2)


def test_g5_r1():
    # [R1/normal]
    assert largest_smallest_integers([7, 3, 8, 4, 9, 2, 5, -9]) == (-9, 2)


def test_g6_r1():
    # [R1/normal]
    assert largest_smallest_integers([-1, -3, -5, -6]) == (-1, None)


def test_g7_r1():
    # [R1/normal]
    assert largest_smallest_integers([-1, -3, -5, -6, 0]) == (-1, None)


def test_g8_r1():
    # [R1/normal]
    assert largest_smallest_integers([-6, -4, -4, -3, 1]) == (-3, 1)


def test_g9_r1():
    # [R1/normal]
    assert largest_smallest_integers([-6, -4, -4, -3, -100, 1]) == (-3, 1)


def test_g10_r1():
    # [R1/normal]
    assert largest_smallest_integers([]) == (None, None)


def test_g11_r1():
    # [R1/normal]
    assert largest_smallest_integers([0]) == (None, None)
