"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import starts_one_ends


def test_g1_r1():
    # [R1/normal]
    assert starts_one_ends(2) == 18


def test_g2_r1():
    # [R1/normal]
    assert starts_one_ends(3) == 180


def test_g3_r1():
    # [R1/normal]
    assert starts_one_ends(4) == 1800


def test_g4_r1():
    # [R1/normal]
    assert starts_one_ends(5) == 18000


def test_g5_r1():
    # [R1/normal]
    assert starts_one_ends(1) == 1
