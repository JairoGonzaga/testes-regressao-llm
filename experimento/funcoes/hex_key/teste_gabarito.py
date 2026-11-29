"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import hex_key


def test_g1_r1():
    # [R1/normal]
    assert hex_key('1077E') == 2


def test_g2_r1():
    # [R1/normal]
    assert hex_key('ABED1A33') == 4


def test_g3_r1():
    # [R1/normal]
    assert hex_key('2020') == 2


def test_g4_r1():
    # [R1/normal]
    assert hex_key('123456789ABCDEF0') == 6


def test_g5_r1():
    # [R1/normal]
    assert hex_key('112233445566778899AABBCCDDEEFF00') == 12


def test_g6_r1():
    # [R1/normal]
    assert hex_key('BD') == 2


def test_g7_r1():
    # [R1/fronteira]
    assert hex_key('7') == 1


def test_g8_r1():
    # [R1/normal]
    assert hex_key('DDDD') == 4


def test_g9_r1():
    # [R1/normal]
    assert hex_key('5F3') == 2


def test_g10_r2():
    # [R2/normal]
    assert hex_key('AB') == 1


def test_g11_r2():
    # [R2/normal]
    assert hex_key('0146') == 0


def test_g12_r2():
    # [R2/normal]
    assert hex_key('89ACEF') == 0


def test_g13_r2():
    # [R2/fronteira]
    assert hex_key('1') == 0


def test_g14_r3():
    # [R3/fronteira]
    assert hex_key('') == 0
