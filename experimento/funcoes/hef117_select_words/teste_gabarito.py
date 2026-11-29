"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import select_words


def test_g1_r1():
    # [R1/normal]
    assert select_words('Mary had a little lamb', 4) == ['little']


def test_g2_r1():
    # [R1/normal]
    assert select_words('Mary had a little lamb', 3) == ['Mary', 'lamb']


def test_g3_r1():
    # [R1/normal]
    assert select_words('simple white space', 2) == []


def test_g4_r1():
    # [R1/normal]
    assert select_words('Hello world', 4) == ['world']


def test_g5_r1():
    # [R1/normal]
    assert select_words('Uncle sam', 3) == ['Uncle']


def test_g6_r1():
    # [R1/normal]
    assert select_words('a b c d e f', 1) == ['b', 'c', 'd', 'f']


def test_g7_r1():
    # [R1/normal]
    assert select_words('', 4) == []
