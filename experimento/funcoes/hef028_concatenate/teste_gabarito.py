"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import concatenate


def test_g1_r1():
    # [R1/normal]
    assert concatenate(['x', 'y', 'z']) == 'xyz'


def test_g2_r1():
    # [R1/normal]
    assert concatenate(['x', 'y', 'z', 'w', 'k']) == 'xyzwk'


def test_g3_r1():
    # [R1/normal]
    assert concatenate([]) == ''
