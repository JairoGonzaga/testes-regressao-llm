"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import count_upper


def test_g1_r1():
    # [R1/normal]
    assert count_upper('aBCdEf') == 1


def test_g2_r1():
    # [R1/normal]
    assert count_upper('U') == 1


def test_g3_r1():
    # [R1/normal]
    assert count_upper('EEEE') == 2


def test_g4_r1():
    # [R1/normal]
    assert count_upper('abcdefg') == 0


def test_g5_r1():
    # [R1/normal]
    assert count_upper('dBBE') == 0


def test_g6_r1():
    # [R1/normal]
    assert count_upper('B') == 0


def test_g7_r1():
    # [R1/normal]
    assert count_upper('') == 0
