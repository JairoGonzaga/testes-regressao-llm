"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import exchange


def test_g1_r1():
    # [R1/normal]
    assert exchange([1, 2, 3, 4], [1, 2, 3, 4]) == 'YES'


def test_g2_r1():
    # [R1/normal]
    assert exchange([1, 2, 3, 4], [2, 1, 4, 3]) == 'YES'


def test_g3_r1():
    # [R1/normal]
    assert exchange([5, 7, 3], [2, 6, 4]) == 'YES'


def test_g4_r1():
    # [R1/normal]
    assert exchange([100, 200], [200, 200]) == 'YES'


def test_g5_r1():
    # [R1/normal]
    assert exchange([1, 2, 3, 4], [1, 5, 3, 4]) == 'NO'


def test_g6_r1():
    # [R1/normal]
    assert exchange([5, 7, 3], [2, 6, 3]) == 'NO'


def test_g7_r1():
    # [R1/normal]
    assert exchange([3, 2, 6, 1, 8, 9], [3, 5, 5, 1, 1, 1]) == 'NO'
