"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import cycpattern_check


def test_g1_r1():
    # [R1/normal]
    assert cycpattern_check('efef', 'fee') == True


def test_g2_r1():
    # [R1/normal]
    assert cycpattern_check('winemtt', 'tinem') == True


def test_g3_r1():
    # [R1/normal]
    assert cycpattern_check('xyzw', 'xyw') == False


def test_g4_r1():
    # [R1/normal]
    assert cycpattern_check('yello', 'ell') == True


def test_g5_r1():
    # [R1/normal]
    assert cycpattern_check('whattup', 'ptut') == False


def test_g6_r1():
    # [R1/normal]
    assert cycpattern_check('abab', 'aabb') == False
