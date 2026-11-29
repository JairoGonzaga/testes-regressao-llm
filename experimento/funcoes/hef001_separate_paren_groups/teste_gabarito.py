"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import separate_paren_groups


def test_g1_r1():
    # [R1/normal]
    assert separate_paren_groups('(()()) ((())) () ((())()())') == ['(()())', '((()))', '()', '((())()())']


def test_g2_r1():
    # [R1/normal]
    assert separate_paren_groups('() (()) ((())) (((())))') == ['()', '(())', '((()))', '(((())))']


def test_g3_r1():
    # [R1/normal]
    assert separate_paren_groups('(()(())((())))') == ['(()(())((())))']


def test_g4_r1():
    # [R1/normal]
    assert separate_paren_groups('( ) (( )) (( )( ))') == ['()', '(())', '(()())']
