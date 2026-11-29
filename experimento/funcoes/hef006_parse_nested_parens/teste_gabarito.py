"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import parse_nested_parens


def test_g1_r1():
    # [R1/normal]
    assert parse_nested_parens('(()()) ((())) () ((())()())') == [2, 3, 1, 3]


def test_g2_r1():
    # [R1/normal]
    assert parse_nested_parens('() (()) ((())) (((())))') == [1, 2, 3, 4]


def test_g3_r1():
    # [R1/normal]
    assert parse_nested_parens('(()(())((())))') == [4]
