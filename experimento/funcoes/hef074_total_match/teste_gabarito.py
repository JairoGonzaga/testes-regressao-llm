"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import total_match


def test_g1_r1():
    # [R1/normal]
    assert total_match(['hi', 'admin'], ['hi', 'hi']) == ['hi', 'hi']


def test_g2_r1():
    # [R1/normal]
    assert total_match(['hi', 'admin'], ['hi', 'hi', 'admin', 'project']) == ['hi', 'admin']


def test_g3_r1():
    # [R1/normal]
    assert total_match(['4'], ['1', '2', '3', '4', '5']) == ['4']


def test_g4_r1():
    # [R1/normal]
    assert total_match(['hi', 'admin'], ['hI', 'Hi']) == ['hI', 'Hi']


def test_g5_r1():
    # [R1/normal]
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hi']) == ['hI', 'hi', 'hi']


def test_g6_r1():
    # [R1/normal]
    assert total_match(['hi', 'admin'], ['hI', 'hi', 'hii']) == ['hi', 'admin']


def test_g7_r1():
    # [R1/normal]
    assert total_match([], ['this']) == []


def test_g8_r1():
    # [R1/normal]
    assert total_match(['this'], []) == []


def test_g9_r1():
    # [R1/normal]
    assert total_match([], []) == []
