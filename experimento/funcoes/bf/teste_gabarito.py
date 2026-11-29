"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import bf


def test_g1_r1():
    # [R1/normal]
    assert bf('Mercury', 'Neptune') == ('Venus', 'Earth', 'Mars', 'Jupiter', 'Saturn', 'Uranus')


def test_g2_r1():
    # [R1/normal]
    assert bf('Neptune', 'Mercury') == ('Venus', 'Earth', 'Mars', 'Jupiter', 'Saturn', 'Uranus')


def test_g3_r2():
    # [R2/normal]
    assert bf('Jupiter', 'Neptune') == ('Saturn', 'Uranus')


def test_g4_r2():
    # [R2/normal]
    assert bf('Earth', 'Mercury') == ('Venus',)


def test_g5_r2():
    # [R2/normal]
    assert bf('Mercury', 'Uranus') == ('Venus', 'Earth', 'Mars', 'Jupiter', 'Saturn')


def test_g6_r2():
    # [R2/normal]
    assert bf('Neptune', 'Venus') == ('Earth', 'Mars', 'Jupiter', 'Saturn', 'Uranus')


def test_g7_r2():
    # [R2/fronteira]
    assert bf('Venus', 'Mars') == ('Earth',)


def test_g8_r2():
    # [R2/fronteira]
    assert bf('Mars', 'Venus') == ('Earth',)


def test_g9_r3():
    # [R3/fronteira]
    assert bf('Earth', 'Earth') == ()


def test_g10_r3():
    # [R3/fronteira]
    assert bf('Mars', 'Earth') == ()


def test_g11_r3():
    # [R3/fronteira]
    assert bf('Earth', 'Mars') == ()


def test_g12_r3():
    # [R3/fronteira]
    assert bf('Uranus', 'Neptune') == ()


def test_g13_r4():
    # [R4/invalida]
    assert bf('Jupiter', 'Makemake') == ()


def test_g14_r4():
    # [R4/invalida]
    assert bf('Pluto', 'Earth') == ()


def test_g15_r4():
    # [R4/invalida]
    assert bf('earth', 'Mars') == ()


def test_g16_r4():
    # [R4/invalida]
    assert bf('', 'Venus') == ()


def test_g17_r4():
    # [R4/invalida]
    assert bf('Mercury', 'Jupyter') == ()
