"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import fix_spaces


def test_g1_r1():
    # [R1/normal]
    assert fix_spaces('Mudasir Hanif ') == 'Mudasir_Hanif_'


def test_g2_r1():
    # [R1/normal]
    assert fix_spaces('Example') == 'Example'


def test_g3_r1():
    # [R1/normal]
    assert fix_spaces('Yellow Yellow  Dirty  Fellow') == 'Yellow_Yellow__Dirty__Fellow'


def test_g4_r1():
    # [R1/normal]
    assert fix_spaces('Exa   mple') == 'Exa-mple'


def test_g5_r1():
    # [R1/normal]
    assert fix_spaces('   Exa 1 2 2 mple') == '-Exa_1_2_2_mple'
