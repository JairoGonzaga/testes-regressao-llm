"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import words_string


def test_g1_r1():
    # [R1/normal]
    assert words_string('Hi, my name is John') == ['Hi', 'my', 'name', 'is', 'John']


def test_g2_r1():
    # [R1/normal]
    assert words_string('One, two, three, four, five, six') == ['One', 'two', 'three', 'four', 'five', 'six']


def test_g3_r1():
    # [R1/normal]
    assert words_string('Hi, my name') == ['Hi', 'my', 'name']


def test_g4_r1():
    # [R1/normal]
    assert words_string('One,, two, three, four, five, six,') == ['One', 'two', 'three', 'four', 'five', 'six']


def test_g5_r1():
    # [R1/normal]
    assert words_string('ahmed     , gamal') == ['ahmed', 'gamal']


def test_g6_r1():
    # [R1/normal]
    assert words_string('') == []
