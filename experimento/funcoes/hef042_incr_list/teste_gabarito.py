"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import incr_list


def test_g1_r1():
    # [R1/normal]
    assert incr_list([3, 2, 1]) == [4, 3, 2]


def test_g2_r1():
    # [R1/normal]
    assert incr_list([5, 2, 5, 2, 3, 3, 9, 0, 123]) == [6, 3, 6, 3, 4, 4, 10, 1, 124]


def test_g3_r1():
    # [R1/normal]
    assert incr_list([]) == []
