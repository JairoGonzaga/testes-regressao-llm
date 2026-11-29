"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import get_closest_vowel


def test_g1_r1():
    # [R1/normal]
    assert get_closest_vowel('easy') == ''


def test_g2_r1():
    # [R1/normal]
    assert get_closest_vowel('eAsy') == ''


def test_g3_r1():
    # [R1/normal]
    assert get_closest_vowel('ali') == ''


def test_g4_r1():
    # [R1/normal]
    assert get_closest_vowel('ab') == ''


def test_g5_r1():
    # [R1/normal]
    assert get_closest_vowel('ba') == ''


def test_g6_r1():
    # [R1/normal]
    assert get_closest_vowel('quick') == ''


def test_g7_r1():
    # [R1/normal]
    assert get_closest_vowel('Asia') == ''


def test_g8_r1():
    # [R1/normal]
    assert get_closest_vowel('yogurt') == 'u'


def test_g9_r1():
    # [R1/normal]
    assert get_closest_vowel('full') == 'u'


def test_g10_r1():
    # [R1/normal]
    assert get_closest_vowel('bad') == 'a'


def test_g11_r1():
    # [R1/normal]
    assert get_closest_vowel('most') == 'o'


def test_g12_r1():
    # [R1/normal]
    assert get_closest_vowel('anime') == 'i'


def test_g13_r1():
    # [R1/normal]
    assert get_closest_vowel('Above') == 'o'
