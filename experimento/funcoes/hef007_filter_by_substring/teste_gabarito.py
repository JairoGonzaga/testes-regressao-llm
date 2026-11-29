"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import filter_by_substring


def test_g1_r1():
    # [R1/normal]
    assert filter_by_substring(['xxx', 'asd', 'xxy', 'john doe', 'xxxAAA', 'xxx'], 'xxx') == ['xxx', 'xxxAAA', 'xxx']


def test_g2_r1():
    # [R1/normal]
    assert filter_by_substring(['xxx', 'asd', 'aaaxxy', 'john doe', 'xxxAAA', 'xxx'], 'xx') == ['xxx', 'aaaxxy', 'xxxAAA', 'xxx']


def test_g3_r1():
    # [R1/normal]
    assert filter_by_substring(['grunt', 'trumpet', 'prune', 'gruesome'], 'run') == ['grunt', 'prune']


def test_g4_r1():
    # [R1/normal]
    assert filter_by_substring([], 'john') == []
