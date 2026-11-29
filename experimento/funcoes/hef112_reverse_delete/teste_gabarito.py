"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import reverse_delete


def test_g1_r1():
    # [R1/normal]
    assert reverse_delete('abcde', 'ae') == ('bcd', False)


def test_g2_r1():
    # [R1/normal]
    assert reverse_delete('abcdef', 'b') == ('acdef', False)


def test_g3_r1():
    # [R1/normal]
    assert reverse_delete('abcdedcba', 'ab') == ('cdedc', True)


def test_g4_r1():
    # [R1/normal]
    assert reverse_delete('dwik', 'w') == ('dik', False)


def test_g5_r1():
    # [R1/normal]
    assert reverse_delete('a', 'a') == ('', True)


def test_g6_r1():
    # [R1/normal]
    assert reverse_delete('abcdedcba', '') == ('abcdedcba', True)


def test_g7_r1():
    # [R1/normal]
    assert reverse_delete('abcdedcba', 'v') == ('abcdedcba', True)


def test_g8_r1():
    # [R1/normal]
    assert reverse_delete('vabba', 'v') == ('abba', True)


def test_g9_r1():
    # [R1/normal]
    assert reverse_delete('mamma', 'mia') == ('', True)
