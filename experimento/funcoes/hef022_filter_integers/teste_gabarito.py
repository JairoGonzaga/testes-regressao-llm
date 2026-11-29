"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import filter_integers


def test_g1_r1():
    # [R1/normal]
    assert filter_integers([4, {}, [], 23.2, 9, 'adasd']) == [4, 9]


def test_g2_r1():
    # [R1/normal]
    assert filter_integers([3, 'c', 3, 3, 'a', 'b']) == [3, 3, 3]


def test_g3_r1():
    # [R1/normal]
    assert filter_integers([]) == []
