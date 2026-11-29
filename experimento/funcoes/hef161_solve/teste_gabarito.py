"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import solve


def test_g1_r1():
    # [R1/normal]
    assert solve('AsDf') == 'aSdF'


def test_g2_r1():
    # [R1/normal]
    assert solve('ab') == 'AB'


def test_g3_r1():
    # [R1/normal]
    assert solve('#a@C') == '#A@c'


def test_g4_r1():
    # [R1/normal]
    assert solve('#AsdfW^45') == '#aSDFw^45'


def test_g5_r1():
    # [R1/normal]
    assert solve('#$a^D') == '#$A^d'


def test_g6_r1():
    # [R1/normal]
    assert solve('#ccc') == '#CCC'


def test_g7_r1():
    # [R1/normal]
    assert solve('1234') == '4321'


def test_g8_r1():
    # [R1/normal]
    assert solve('#6@2') == '2@6#'
