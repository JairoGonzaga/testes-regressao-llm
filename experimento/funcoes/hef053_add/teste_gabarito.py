"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import add


def test_g1_r1():
    # [R1/normal]
    assert add(0, 1) == 1


def test_g2_r1():
    # [R1/normal]
    assert add(1, 0) == 1


def test_g3_r1():
    # [R1/normal]
    assert add(2, 3) == 5


def test_g4_r1():
    # [R1/normal]
    assert add(5, 7) == 12


def test_g5_r1():
    # [R1/normal]
    assert add(7, 5) == 12


def test_g6_r1():
    # [R1/normal]
    assert add(414, 13) == 427


def test_g7_r1():
    # [R1/normal]
    assert add(244, 805) == 1049


def test_g8_r1():
    # [R1/normal]
    assert add(243, 357) == 600


def test_g9_r1():
    # [R1/normal]
    assert add(946, 481) == 1427


def test_g10_r1():
    # [R1/normal]
    assert add(709, 773) == 1482


def test_g11_r1():
    # [R1/normal]
    assert add(871, 542) == 1413


def test_g12_r1():
    # [R1/normal]
    assert add(799, 176) == 975


def test_g13_r1():
    # [R1/normal]
    assert add(892, 380) == 1272


def test_g14_r1():
    # [R1/normal]
    assert add(698, 727) == 1425


def test_g15_r1():
    # [R1/normal]
    assert add(279, 30) == 309


def test_g16_r1():
    # [R1/normal]
    assert add(155, 971) == 1126


def test_g17_r1():
    # [R1/normal]
    assert add(137, 955) == 1092


def test_g18_r1():
    # [R1/normal]
    assert add(728, 103) == 831


def test_g19_r1():
    # [R1/normal]
    assert add(323, 635) == 958


def test_g20_r1():
    # [R1/normal]
    assert add(362, 817) == 1179


def test_g21_r1():
    # [R1/normal]
    assert add(455, 655) == 1110


def test_g22_r1():
    # [R1/normal]
    assert add(725, 235) == 960


def test_g23_r1():
    # [R1/normal]
    assert add(968, 161) == 1129


def test_g24_r1():
    # [R1/normal]
    assert add(482, 610) == 1092


def test_g25_r1():
    # [R1/normal]
    assert add(17, 688) == 705


def test_g26_r1():
    # [R1/normal]
    assert add(942, 784) == 1726


def test_g27_r1():
    # [R1/normal]
    assert add(792, 816) == 1608


def test_g28_r1():
    # [R1/normal]
    assert add(4, 390) == 394


def test_g29_r1():
    # [R1/normal]
    assert add(595, 294) == 889


def test_g30_r1():
    # [R1/normal]
    assert add(721, 599) == 1320
