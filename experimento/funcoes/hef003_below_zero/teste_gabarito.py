"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import below_zero


def test_g1_r1():
    # [R1/normal]
    assert below_zero([1, 2, -3, 1, 2, -3]) == False


def test_g2_r1():
    # [R1/normal]
    assert below_zero([1, 2, -4, 5, 6]) == True


def test_g3_r1():
    # [R1/normal]
    assert below_zero([1, -1, 2, -2, 5, -5, 4, -4]) == False


def test_g4_r1():
    # [R1/normal]
    assert below_zero([1, -2, 2, -2, 5, -5, 4, -4]) == True


def test_g5_r1():
    # [R1/normal]
    assert below_zero([]) == False


def test_g6_r1():
    # [R1/normal]
    assert below_zero([1, -1, 2, -2, 5, -5, 4, -5]) == True
