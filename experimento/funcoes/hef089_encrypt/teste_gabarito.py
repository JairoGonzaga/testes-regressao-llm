"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import encrypt


def test_g1_r1():
    # [R1/normal]
    assert encrypt('faewfawefaewg') == 'jeiajeaijeiak'


def test_g2_r1():
    # [R1/normal]
    assert encrypt('hellomyfriend') == 'lippsqcjvmirh'


def test_g3_r1():
    # [R1/normal]
    assert encrypt('dxzdlmnilfuhmilufhlihufnmlimnufhlimnufhfucufh') == 'hbdhpqrmpjylqmpyjlpmlyjrqpmqryjlpmqryjljygyjl'


def test_g4_r1():
    # [R1/normal]
    assert encrypt('hi') == 'lm'


def test_g5_r1():
    # [R1/normal]
    assert encrypt('asdfghjkl') == 'ewhjklnop'


def test_g6_r1():
    # [R1/normal]
    assert encrypt('gf') == 'kj'


def test_g7_r1():
    # [R1/normal]
    assert encrypt('et') == 'ix'


def test_g8_r1():
    # [R1/normal]
    assert encrypt('a') == 'e'
