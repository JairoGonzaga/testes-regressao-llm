"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import below_threshold


def test_g1_r1():
    # [R1/normal]
    assert below_threshold([1, 2, 4, 10], 100) == True


def test_g2_r1():
    # [R1/normal]
    assert below_threshold([1, 20, 4, 10], 5) == False


def test_g3_r1():
    # [R1/normal]
    assert below_threshold([1, 20, 4, 10], 21) == True


def test_g4_r1():
    # [R1/normal]
    assert below_threshold([1, 20, 4, 10], 22) == True


def test_g5_r1():
    # [R1/normal]
    assert below_threshold([1, 8, 4, 10], 11) == True


def test_g6_r1():
    # [R1/normal]
    assert below_threshold([1, 8, 4, 10], 10) == False
