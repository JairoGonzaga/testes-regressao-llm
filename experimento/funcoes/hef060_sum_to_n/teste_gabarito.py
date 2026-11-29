"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import sum_to_n


def test_g1_r1():
    # [R1/normal]
    assert sum_to_n(1) == 1


def test_g2_r1():
    # [R1/normal]
    assert sum_to_n(6) == 21


def test_g3_r1():
    # [R1/normal]
    assert sum_to_n(11) == 66


def test_g4_r1():
    # [R1/normal]
    assert sum_to_n(30) == 465


def test_g5_r1():
    # [R1/normal]
    assert sum_to_n(100) == 5050
