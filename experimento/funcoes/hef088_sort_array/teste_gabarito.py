"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import sort_array


def test_g1_r1():
    # [R1/normal]
    assert sort_array([2, 4, 3, 0, 1, 5]) == [0, 1, 2, 3, 4, 5]


def test_g2_r1():
    # [R1/normal]
    assert sort_array([2, 4, 3, 0, 1, 5, 6]) == [6, 5, 4, 3, 2, 1, 0]


def test_g3_r1():
    # [R1/normal]
    assert sort_array([2, 1]) == [1, 2]


def test_g4_r1():
    # [R1/normal]
    assert sort_array([15, 42, 87, 32, 11, 0]) == [0, 11, 15, 32, 42, 87]


def test_g5_r1():
    # [R1/normal]
    assert sort_array([21, 14, 23, 11]) == [23, 21, 14, 11]


def test_g6_r1():
    # [R1/normal]
    assert sort_array([]) == []


def test_g7_r1():
    # [R1/normal]
    assert sort_array([5]) == [5]
