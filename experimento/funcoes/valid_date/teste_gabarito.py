"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import valid_date


def test_g1_r1():
    # [R1/invalida]
    assert valid_date('') == False


def test_g2_r1():
    # [R1/invalida]
    assert valid_date('06/04/2020') == False


def test_g3_r1():
    # [R1/invalida]
    assert valid_date('04122003') == False


def test_g4_r1():
    # [R1/invalida]
    assert valid_date('20030412') == False


def test_g5_r1():
    # [R1/invalida]
    assert valid_date('2003-04') == False


def test_g6_r1():
    # [R1/invalida]
    assert valid_date('04-2003') == False


def test_g7_r1():
    # [R1/invalida]
    assert valid_date('ab-cd-efgh') == False


def test_g8_r1():
    # [R1/invalida]
    assert valid_date('01-01-2020-01') == False


def test_g9_r2():
    # [R2/invalida]
    assert valid_date('15-01-2012') == False


def test_g10_r2():
    # [R2/fronteira]
    assert valid_date('00-10-2020') == False


def test_g11_r2():
    # [R2/fronteira]
    assert valid_date('13-01-2000') == False


def test_g12_r2():
    # [R2/fronteira]
    assert valid_date('12-31-1999') == True


def test_g13_r2():
    # [R2/fronteira]
    assert valid_date('01-01-2007') == True


def test_g14_r2():
    # [R2/invalida]
    assert valid_date('2003-04-12') == False


def test_g15_r2():
    # [R2/invalida]
    assert valid_date('21-31-2000') == False


def test_g16_r3():
    # [R3/normal]
    assert valid_date('03-11-2000') == True


def test_g17_r3():
    # [R3/fronteira]
    assert valid_date('01-31-2020') == True


def test_g18_r3():
    # [R3/fronteira]
    assert valid_date('03-32-2011') == False


def test_g19_r3():
    # [R3/fronteira]
    assert valid_date('07-00-2010') == False


def test_g20_r3():
    # [R3/normal]
    assert valid_date('12-30-2020') == True


def test_g21_r3():
    # [R3/fronteira]
    assert valid_date('08-31-2001') == True


def test_g22_r3():
    # [R3/normal]
    assert valid_date('10-01-2000') == True


def test_g23_r4():
    # [R4/fronteira]
    assert valid_date('04-30-2020') == True


def test_g24_r4():
    # [R4/fronteira]
    assert valid_date('04-31-3000') == False


def test_g25_r4():
    # [R4/normal]
    assert valid_date('06-04-2020') == True


def test_g26_r4():
    # [R4/fronteira]
    assert valid_date('04-0-2040') == False


def test_g27_r4():
    # [R4/fronteira]
    assert valid_date('09-31-2021') == False


def test_g28_r4():
    # [R4/fronteira]
    assert valid_date('11-30-2000') == True


def test_g29_r4():
    # [R4/normal]
    assert valid_date('06-06-2005') == True


def test_g30_r4():
    # [R4/normal]
    assert valid_date('04-12-2003') == True


def test_g31_r5():
    # [R5/fronteira]
    assert valid_date('02-29-2001') == True


def test_g32_r5():
    # [R5/fronteira]
    assert valid_date('02-30-2020') == False


def test_g33_r5():
    # [R5/fronteira]
    assert valid_date('02-00-2020') == False


def test_g34_r5():
    # [R5/normal]
    assert valid_date('02-28-2020') == True


def test_g35_r5():
    # [R5/fronteira]
    assert valid_date('02-01-2020') == True


def test_g36_r3():
    # [R3/fronteira]
    assert valid_date('01-32-2020') == False


def test_g37_r3():
    # [R3/fronteira]
    assert valid_date('05-00-2016') == False


def test_g38_r3():
    # [R3/fronteira]
    assert valid_date('08-32-2004') == False


def test_g39_r3():
    # [R3/fronteira]
    assert valid_date('10-00-2068') == False


def test_g40_r3():
    # [R3/fronteira]
    assert valid_date('12-32-2045') == False


def test_g41_r4():
    # [R4/fronteira]
    assert valid_date('06-31-2020') == False


def test_g42_r4():
    # [R4/fronteira]
    assert valid_date('11-01-2094') == True


def test_g43_r6():
    # [R6/normal]
    assert valid_date('05-17-1987') == True
