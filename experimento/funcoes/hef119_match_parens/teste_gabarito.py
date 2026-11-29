"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import match_parens


def test_g1_r1():
    # [R1/normal]
    assert match_parens(['()(', ')']) == 'Yes'


def test_g2_r1():
    # [R1/normal]
    assert match_parens([')', ')']) == 'No'


def test_g3_r1():
    # [R1/normal]
    assert match_parens(['(()(())', '())())']) == 'No'


def test_g4_r1():
    # [R1/normal]
    assert match_parens([')())', '(()()(']) == 'Yes'


def test_g5_r1():
    # [R1/normal]
    assert match_parens(['(())))', '(()())((']) == 'Yes'


def test_g6_r1():
    # [R1/normal]
    assert match_parens(['()', '())']) == 'No'


def test_g7_r1():
    # [R1/normal]
    assert match_parens(['(()(', '()))()']) == 'Yes'


def test_g8_r1():
    # [R1/normal]
    assert match_parens(['((((', '((())']) == 'No'


def test_g9_r1():
    # [R1/normal]
    assert match_parens([')(()', '(()(']) == 'No'


def test_g10_r1():
    # [R1/normal]
    assert match_parens([')(', ')(']) == 'No'


def test_g11_r1():
    # [R1/normal]
    assert match_parens(['(', ')']) == 'Yes'


def test_g12_r1():
    # [R1/normal]
    assert match_parens([')', '(']) == 'Yes'
