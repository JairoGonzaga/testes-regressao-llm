"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import sort_numbers


def test_g1_r1():
    # [R1/normal]
    assert sort_numbers('five zero four seven nine eight') == 'zero four five seven eight nine'


def test_g2_r1():
    # [R1/normal]
    assert sort_numbers('six five four three two one zero') == 'zero one two three four five six'


def test_g3_r1():
    # [R1/normal]
    assert sort_numbers('') == ''


def test_g4_r1():
    # [R1/normal]
    assert sort_numbers('three') == 'three'


def test_g5_r1():
    # [R1/normal]
    assert sort_numbers('three five nine') == 'three five nine'
