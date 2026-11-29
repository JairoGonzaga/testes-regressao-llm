"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import find_max


def test_g1_r1():
    # [R1/normal]
    assert find_max(['name', 'of', 'string']) == 'string'


def test_g2_r1():
    # [R1/normal]
    assert find_max(['we', 'are', 'gonna', 'rock']) == 'gonna'


def test_g3_r1():
    # [R1/normal]
    assert find_max(['we', 'are', 'a', 'mad', 'nation']) == 'nation'


def test_g4_r1():
    # [R1/normal]
    assert find_max(['this', 'is', 'a', 'prrk']) == 'this'


def test_g5_r1():
    # [R1/normal]
    assert find_max(['name', 'enam', 'game']) == 'enam'


def test_g6_r1():
    # [R1/normal]
    assert find_max(['aaaaaaa', 'bb', 'cc']) == 'aaaaaaa'


def test_g7_r1():
    # [R1/normal]
    assert find_max(['abc', 'cba']) == 'abc'


def test_g8_r1():
    # [R1/normal]
    assert find_max(['play', 'this', 'game', 'of', 'footbott']) == 'footbott'


def test_g9_r1():
    # [R1/normal]
    assert find_max(['b']) == 'b'


def test_g10_r1():
    # [R1/normal]
    assert find_max(['play', 'play', 'play']) == 'play'
