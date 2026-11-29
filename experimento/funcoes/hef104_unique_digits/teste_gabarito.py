"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import unique_digits


def test_g1_r1():
    # [R1/normal]
    assert unique_digits([15, 33, 1422, 1]) == [1, 15, 33]


def test_g2_r1():
    # [R1/normal]
    assert unique_digits([12345, 2033, 111, 151]) == [111, 151]


def test_g3_r1():
    # [R1/normal]
    assert unique_digits([135, 103, 31]) == [31, 135]


def test_g4_r1():
    # [R1/normal]
    assert unique_digits([152, 323, 1422, 10]) == []
