"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import how_many_times


def test_g1_r1():
    # [R1/normal]
    assert how_many_times('xyxyxyx', 'x') == 4


def test_g2_r1():
    # [R1/normal]
    assert how_many_times('cacacacac', 'cac') == 4


def test_g3_r1():
    # [R1/normal]
    assert how_many_times('', 'x') == 0


def test_g4_r1():
    # [R1/normal]
    assert how_many_times('john doe', 'john') == 1
