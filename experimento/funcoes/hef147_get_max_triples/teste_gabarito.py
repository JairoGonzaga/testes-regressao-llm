"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import get_max_triples


def test_g1_r1():
    # [R1/normal]
    assert get_max_triples(5) == 1


def test_g2_r1():
    # [R1/normal]
    assert get_max_triples(6) == 4


def test_g3_r1():
    # [R1/normal]
    assert get_max_triples(10) == 36


def test_g4_r1():
    # [R1/normal]
    assert get_max_triples(100) == 53361
