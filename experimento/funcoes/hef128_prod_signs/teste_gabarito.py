"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import prod_signs


def test_g1_r1():
    # [R1/normal]
    assert prod_signs([1, 2, 2, -4]) == -9


def test_g2_r1():
    # [R1/normal]
    assert prod_signs([1, 1, 1, 2, 3, -1, 1]) == -10


def test_g3_r1():
    # [R1/normal]
    assert prod_signs([2, 4, 1, 2, -1, -1, 9]) == 20


def test_g4_r1():
    # [R1/normal]
    assert prod_signs([-1, 1, -1, 1]) == 4


def test_g5_r1():
    # [R1/normal]
    assert prod_signs([-1, 1, 1, 1]) == -4


def test_g6_r1():
    # [R1/normal]
    assert prod_signs([0, 1]) == 0


def test_g7_r1():
    # [R1/normal]
    assert prod_signs([]) == None


def test_g8_r1():
    # [R1/normal]
    assert prod_signs([-1, 1, 1, 0]) == 0
