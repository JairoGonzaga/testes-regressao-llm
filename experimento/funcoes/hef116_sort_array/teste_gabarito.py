"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import sort_array


def test_g1_r1():
    # [R1/normal]
    assert sort_array([1, 5, 2, 3, 4]) == [1, 2, 4, 3, 5]


def test_g2_r1():
    # [R1/normal]
    assert sort_array([-2, -3, -4, -5, -6]) == [-4, -2, -6, -5, -3]


def test_g3_r1():
    # [R1/normal]
    assert sort_array([1, 0, 2, 3, 4]) == [0, 1, 2, 4, 3]


def test_g4_r1():
    # [R1/normal]
    assert sort_array([2, 5, 77, 4, 5, 3, 5, 7, 2, 3, 4]) == [2, 2, 4, 4, 3, 3, 5, 5, 5, 7, 77]


def test_g5_r1():
    # [R1/normal]
    assert sort_array([3, 6, 44, 12, 32, 5]) == [32, 3, 5, 6, 12, 44]


def test_g6_r1():
    # [R1/normal]
    assert sort_array([]) == []


def test_g7_r1():
    # [R1/normal]
    assert sort_array([2, 4, 8, 16, 32]) == [2, 4, 8, 16, 32]
