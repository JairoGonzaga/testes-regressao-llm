"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import get_row


def test_g1_r1():
    # [R1/normal]
    assert get_row([[1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 1, 6], [1, 2, 3, 4, 5, 1]], 1) == [(0, 0), (1, 4), (1, 0), (2, 5), (2, 0)]


def test_g2_r1():
    # [R1/normal]
    assert get_row([[1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 5, 6]], 2) == [(0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1)]


def test_g3_r1():
    # [R1/normal]
    assert get_row([[1, 2, 3, 4, 5, 6], [1, 2, 3, 4, 5, 6], [1, 1, 3, 4, 5, 6], [1, 2, 1, 4, 5, 6], [1, 2, 3, 1, 5, 6], [1, 2, 3, 4, 1, 6], [1, 2, 3, 4, 5, 1]], 1) == [(0, 0), (1, 0), (2, 1), (2, 0), (3, 2), (3, 0), (4, 3), (4, 0), (5, 4), (5, 0), (6, 5), (6, 0)]


def test_g4_r1():
    # [R1/normal]
    assert get_row([], 1) == []


def test_g5_r1():
    # [R1/normal]
    assert get_row([[1]], 2) == []


def test_g6_r1():
    # [R1/normal]
    assert get_row([[], [1], [1, 2, 3]], 3) == [(2, 2)]
