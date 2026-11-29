"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import remove_duplicates


def test_g1_r1():
    # [R1/normal]
    assert remove_duplicates([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_g2_r1():
    # [R1/normal]
    assert remove_duplicates([1, 2, 3, 2, 4, 3, 5]) == [1, 4, 5]


def test_g3_r1():
    # [R1/normal]
    assert remove_duplicates([]) == []
