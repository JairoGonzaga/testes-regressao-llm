"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import longest


def test_g1_r1():
    # [R1/normal]
    assert longest(['x', 'y', 'z']) == 'x'


def test_g2_r1():
    # [R1/normal]
    assert longest(['x', 'yyy', 'zzzz', 'www', 'kkkk', 'abc']) == 'zzzz'


def test_g3_r1():
    # [R1/normal]
    assert longest([]) == None
