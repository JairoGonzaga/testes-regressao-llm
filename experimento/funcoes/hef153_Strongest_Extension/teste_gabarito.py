"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import Strongest_Extension


def test_g1_r1():
    # [R1/normal]
    assert Strongest_Extension('Watashi', ['tEN', 'niNE', 'eIGHt8OKe']) == 'Watashi.eIGHt8OKe'


def test_g2_r1():
    # [R1/normal]
    assert Strongest_Extension('Boku123', ['nani', 'NazeDa', 'YEs.WeCaNe', '32145tggg']) == 'Boku123.YEs.WeCaNe'


def test_g3_r1():
    # [R1/normal]
    assert Strongest_Extension('__YESIMHERE', ['t', 'eMptY', 'nothing', 'zeR00', 'NuLl__', '123NoooneB321']) == '__YESIMHERE.NuLl__'


def test_g4_r1():
    # [R1/normal]
    assert Strongest_Extension('K', ['Ta', 'TAR', 't234An', 'cosSo']) == 'K.TAR'


def test_g5_r1():
    # [R1/normal]
    assert Strongest_Extension('__HAHA', ['Tab', '123', '781345', '-_-']) == '__HAHA.123'


def test_g6_r1():
    # [R1/normal]
    assert Strongest_Extension('YameRore', ['HhAas', 'okIWILL123', 'WorkOut', 'Fails', '-_-']) == 'YameRore.okIWILL123'


def test_g7_r1():
    # [R1/normal]
    assert Strongest_Extension('finNNalLLly', ['Die', 'NowW', 'Wow', 'WoW']) == 'finNNalLLly.WoW'


def test_g8_r1():
    # [R1/normal]
    assert Strongest_Extension('_', ['Bb', '91245']) == '_.Bb'


def test_g9_r1():
    # [R1/normal]
    assert Strongest_Extension('Sp', ['671235', 'Bb']) == 'Sp.671235'
