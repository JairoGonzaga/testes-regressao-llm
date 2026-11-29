"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import solution


def test_g1_r1():
    # [R1/normal]
    assert solution([5, 8, 7, 1]) == 12


def test_g2_r1():
    # [R1/normal]
    assert solution([3, 3, 3, 3, 3]) == 9


def test_g3_r1():
    # [R1/normal]
    assert solution([30, 13, 24, 321]) == 0


def test_g4_r1():
    # [R1/normal]
    assert solution([5, 9]) == 5


def test_g5_r1():
    # [R1/normal]
    assert solution([30, 13, 23, 32]) == 23


def test_g6_r1():
    # [R1/normal]
    assert solution([3, 13, 2, 9]) == 3


def test_g7_r1():
    # [R1/normal]
    assert solution([2, 4, 8]) == 0
