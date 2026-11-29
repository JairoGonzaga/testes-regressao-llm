"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import strlen


def test_g1_r1():
    # [R1/normal]
    assert strlen('') == 0


def test_g2_r1():
    # [R1/normal]
    assert strlen('x') == 1


def test_g3_r1():
    # [R1/normal]
    assert strlen('asdasnakj') == 9
