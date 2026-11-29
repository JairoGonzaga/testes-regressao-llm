"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import sort_third


def test_g1_r1():
    # [R1/normal]
    assert sort_third([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == [1, 3, -5, 2, -3, 3, 5, 0, 123, 9, -10]


def test_g2_r1():
    # [R1/normal]
    assert sort_third([5, 8, -12, 4, 23, 2, 3, 11, 12, -10]) == [-10, 8, -12, 3, 23, 2, 4, 11, 12, 5]


def test_g3_r1():
    # [R1/normal]
    assert sort_third([5, 6, 3, 4, 8, 9, 2]) == [2, 6, 3, 4, 8, 9, 5]


def test_g4_r1():
    # [R1/normal]
    assert sort_third([5, 8, 3, 4, 6, 9, 2]) == [2, 8, 3, 4, 6, 9, 5]


def test_g5_r1():
    # [R1/normal]
    assert sort_third([5, 6, 9, 4, 8, 3, 2]) == [2, 6, 9, 4, 8, 3, 5]


def test_g6_r1():
    # [R1/normal]
    assert sort_third([5, 6, 3, 4, 8, 9, 2, 1]) == [2, 6, 3, 4, 8, 9, 5, 1]


def test_g7_r1():
    # [R1/normal]
    assert sort_third([1, 2, 3]) == [1, 2, 3]
