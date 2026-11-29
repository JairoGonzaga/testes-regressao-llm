"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import filter_by_prefix


def test_g1_r1():
    # [R1/normal]
    assert filter_by_prefix(['xxx', 'asd', 'xxy', 'john doe', 'xxxAAA', 'xxx'], 'xxx') == ['xxx', 'xxxAAA', 'xxx']


def test_g2_r1():
    # [R1/normal]
    assert filter_by_prefix([], 'john') == []
