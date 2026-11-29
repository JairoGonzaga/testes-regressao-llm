"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import sorted_list_sum


def test_g1_r1():
    # [R1/normal]
    assert sorted_list_sum(['aaaa', 'bbbb', 'dd', 'cc']) == ['cc', 'dd', 'aaaa', 'bbbb']


def test_g2_r1():
    # [R1/normal]
    assert sorted_list_sum(['aa', 'a', 'aaa']) == ['aa']


def test_g3_r1():
    # [R1/normal]
    assert sorted_list_sum(['school', 'AI', 'asdf', 'b']) == ['AI', 'asdf', 'school']


def test_g4_r1():
    # [R1/normal]
    assert sorted_list_sum(['d', 'b', 'c', 'a']) == []


def test_g5_r1():
    # [R1/normal]
    assert sorted_list_sum(['d', 'dcba', 'abcd', 'a']) == ['abcd', 'dcba']


def test_g6_r1():
    # [R1/normal]
    assert sorted_list_sum(['AI', 'ai', 'au']) == ['AI', 'ai', 'au']


def test_g7_r1():
    # [R1/normal]
    assert sorted_list_sum(['a', 'b', 'b', 'c', 'c', 'a']) == []
