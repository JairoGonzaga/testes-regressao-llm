"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import rescale_to_unit


def test_g1_r1():
    # [R1/normal]
    assert rescale_to_unit([2.0, 49.9]) == [0.0, 1.0]


def test_g2_r1():
    # [R1/normal]
    assert rescale_to_unit([100.0, 49.9]) == [1.0, 0.0]


def test_g3_r1():
    # [R1/normal]
    assert rescale_to_unit([1.0, 2.0, 3.0, 4.0, 5.0]) == [0.0, 0.25, 0.5, 0.75, 1.0]


def test_g4_r1():
    # [R1/normal]
    assert rescale_to_unit([2.0, 1.0, 5.0, 3.0, 4.0]) == [0.25, 0.0, 1.0, 0.5, 0.75]


def test_g5_r1():
    # [R1/normal]
    assert rescale_to_unit([12.0, 11.0, 15.0, 13.0, 14.0]) == [0.25, 0.0, 1.0, 0.5, 0.75]
