"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import histogram


def test_g1_r1():
    # [R1/normal]
    assert histogram('') == {}


def test_g2_r1():
    # [R1/normal]
    assert histogram('a b b a') == {'a': 2, 'b': 2}


def test_g3_r1():
    # [R1/normal]
    assert histogram('a b c a b') == {'a': 2, 'b': 2}


def test_g4_r1():
    # [R1/normal]
    assert histogram('a b c d g') == {'a': 1, 'b': 1, 'c': 1, 'd': 1, 'g': 1}


def test_g5_r1():
    # [R1/normal]
    assert histogram('r t g') == {'r': 1, 't': 1, 'g': 1}


def test_g6_r1():
    # [R1/normal]
    assert histogram('b b b b a') == {'b': 4}


def test_g7_r1():
    # [R1/normal]
    assert histogram('a') == {'a': 1}
