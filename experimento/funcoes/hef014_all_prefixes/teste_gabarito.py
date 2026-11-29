"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import all_prefixes


def test_g1_r1():
    # [R1/normal]
    assert all_prefixes('asdfgh') == ['a', 'as', 'asd', 'asdf', 'asdfg', 'asdfgh']


def test_g2_r1():
    # [R1/normal]
    assert all_prefixes('WWW') == ['W', 'WW', 'WWW']


def test_g3_r1():
    # [R1/normal]
    assert all_prefixes('') == []
