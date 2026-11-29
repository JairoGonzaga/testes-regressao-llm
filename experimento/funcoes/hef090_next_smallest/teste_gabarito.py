"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import next_smallest


def test_g1_r1():
    # [R1/normal]
    assert next_smallest([1, 1, 1, 1, 0]) == 1


def test_g2_r1():
    # [R1/normal]
    assert next_smallest([1, 2, 3, 4, 5]) == 2


def test_g3_r1():
    # [R1/normal]
    assert next_smallest([5, 1, 4, 3, 2]) == 2


def test_g4_r1():
    # [R1/normal]
    assert next_smallest([]) == None


def test_g5_r1():
    # [R1/normal]
    assert next_smallest([1, 1]) == None


def test_g6_r1():
    # [R1/normal]
    assert next_smallest([-35, 34, 12, -45]) == -35
