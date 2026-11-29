"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import count_nums


def test_g1_r1():
    # [R1/normal]
    assert count_nums([-1, -2, 0]) == 0


def test_g2_r1():
    # [R1/normal]
    assert count_nums([1, 1, 2, -2, 3, 4, 5]) == 6


def test_g3_r1():
    # [R1/normal]
    assert count_nums([1, 6, 9, -6, 0, 1, 5]) == 5


def test_g4_r1():
    # [R1/normal]
    assert count_nums([1, 100, 98, -7, 1, -1]) == 4


def test_g5_r1():
    # [R1/normal]
    assert count_nums([0, 1]) == 1


def test_g6_r1():
    # [R1/normal]
    assert count_nums([1]) == 1


def test_g7_r1():
    # [R1/normal]
    assert count_nums([]) == 0


def test_g8_r1():
    # [R1/normal]
    assert count_nums([12, 23, 34, -45, -56, 0]) == 5
