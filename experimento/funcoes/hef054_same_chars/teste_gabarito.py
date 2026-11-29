"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import same_chars


def test_g1_r1():
    # [R1/normal]
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc') == True


def test_g2_r1():
    # [R1/normal]
    assert same_chars('abcd', 'dddddddabc') == True


def test_g3_r1():
    # [R1/normal]
    assert same_chars('dddddddabc', 'abcd') == True


def test_g4_r1():
    # [R1/normal]
    assert same_chars('eabcd', 'dddddddabc') == False


def test_g5_r1():
    # [R1/normal]
    assert same_chars('abcd', 'dddddddabcf') == False


def test_g6_r1():
    # [R1/normal]
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddddabc') == False


def test_g7_r1():
    # [R1/normal]
    assert same_chars('aabb', 'aaccc') == False
