"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import remove_vowels


def test_g1_r1():
    # [R1/normal]
    assert remove_vowels('ybcd') == 'ybcd'


def test_g2_r1():
    # [R1/normal]
    assert remove_vowels('') == ''


def test_g3_r1():
    # [R1/normal]
    assert remove_vowels('abcdef\nghijklm') == 'bcdf\nghjklm'


def test_g4_r1():
    # [R1/normal]
    assert remove_vowels('fedcba') == 'fdcb'


def test_g5_r1():
    # [R1/normal]
    assert remove_vowels('eeeee') == ''


def test_g6_r1():
    # [R1/normal]
    assert remove_vowels('acBAA') == 'cB'


def test_g7_r1():
    # [R1/normal]
    assert remove_vowels('EcBOO') == 'cB'
