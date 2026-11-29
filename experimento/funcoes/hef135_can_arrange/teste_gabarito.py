"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import can_arrange


def test_g1_r1():
    # [R1/normal]
    assert can_arrange([1, 2, 4, 3, 5]) == 3


def test_g2_r1():
    # [R1/normal]
    assert can_arrange([1, 2, 4, 5]) == -1


def test_g3_r1():
    # [R1/normal]
    assert can_arrange([1, 4, 2, 5, 6, 7, 8, 9, 10]) == 2


def test_g4_r1():
    # [R1/normal]
    assert can_arrange([4, 8, 5, 7, 3]) == 4


def test_g5_r1():
    # [R1/normal]
    assert can_arrange([]) == -1
