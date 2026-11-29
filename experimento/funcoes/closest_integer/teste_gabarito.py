"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import closest_integer


def test_g1_r1():
    # [R1/normal]
    assert closest_integer('15.3') == 15


def test_g2_r1():
    # [R1/normal]
    assert closest_integer('15.7') == 16


def test_g3_r1():
    # [R1/normal]
    assert closest_integer('-15.3') == -15


def test_g4_r1():
    # [R1/normal]
    assert closest_integer('-2.75') == -3


def test_g5_r1():
    # [R1/normal]
    assert closest_integer('0.2') == 0


def test_g6_r1():
    # [R1/normal]
    assert closest_integer('-0.4') == 0


def test_g7_r1():
    # [R1/fronteira]
    assert closest_integer('7.49') == 7


def test_g8_r1():
    # [R1/fronteira]
    assert closest_integer('7.51') == 8


def test_g9_r2():
    # [R2/fronteira]
    assert closest_integer('14.5') == 15


def test_g10_r2():
    # [R2/fronteira]
    assert closest_integer('-15.5') == -16


def test_g11_r2():
    # [R2/fronteira]
    assert closest_integer('-14.5') == -15


def test_g12_r2():
    # [R2/fronteira]
    assert closest_integer('0.5') == 1


def test_g13_r2():
    # [R2/fronteira]
    assert closest_integer('-0.5') == -1


def test_g14_r2():
    # [R2/fronteira]
    assert closest_integer('2.50') == 3


def test_g15_r2():
    # [R2/fronteira]
    assert closest_integer('2.5') == 3


def test_g16_r2():
    # [R2/fronteira]
    assert closest_integer('4.5') == 5


def test_g17_r2():
    # [R2/fronteira]
    assert closest_integer('-3.500') == -4


def test_g18_r3():
    # [R3/normal]
    assert closest_integer('10') == 10


def test_g19_r3():
    # [R3/normal]
    assert closest_integer('0') == 0


def test_g20_r3():
    # [R3/normal]
    assert closest_integer('-7') == -7


def test_g21_r3():
    # [R3/normal]
    assert closest_integer('3.0') == 3


def test_g22_r3():
    # [R3/normal]
    assert closest_integer('100') == 100


def test_g23_r3():
    # [R3/fronteira]
    assert closest_integer('4') == 4
