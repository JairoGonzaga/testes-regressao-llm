"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import file_name_check


def test_g1_r1():
    # [R1/normal]
    assert file_name_check('example.txt') == 'Yes'


def test_g2_r1():
    # [R1/normal]
    assert file_name_check('K.dll') == 'Yes'


def test_g3_r1():
    # [R1/normal]
    assert file_name_check('this_is_valid.txt') == 'Yes'


def test_g4_r1():
    # [R1/normal]
    assert file_name_check('no_one#knows.dll') == 'Yes'


def test_g5_r2():
    # [R2/invalida]
    assert file_name_check('final132') == 'No'


def test_g6_r2():
    # [R2/invalida]
    assert file_name_check('all.exe.txt') == 'No'


def test_g7_r2():
    # [R2/invalida]
    assert file_name_check('final..txt') == 'No'


def test_g8_r2():
    # [R2/invalida]
    assert file_name_check('this_is_12valid.6exe4.txt') == 'No'


def test_g9_r2():
    # [R2/invalida]
    assert file_name_check('a.b.exe') == 'No'


def test_g10_r3():
    # [R3/invalida]
    assert file_name_check('.txt') == 'No'


def test_g11_r3():
    # [R3/invalida]
    assert file_name_check('1example.dll') == 'No'


def test_g12_r3():
    # [R3/invalida]
    assert file_name_check('_Y.txt') == 'No'


def test_g13_r3():
    # [R3/invalida]
    assert file_name_check('?aREYA.exe') == 'No'


def test_g14_r3():
    # [R3/invalida]
    assert file_name_check('/this_is_valid.dll') == 'No'


def test_g15_r3():
    # [R3/invalida]
    assert file_name_check('1I563_Yes3.exe') == 'No'


def test_g16_r3():
    # [R3/fronteira]
    assert file_name_check('z.exe') == 'Yes'


def test_g17_r3():
    # [R3/fronteira]
    assert file_name_check('Z.txt') == 'Yes'


def test_g18_r4():
    # [R4/invalida]
    assert file_name_check('s1sdf3.asd') == 'No'


def test_g19_r4():
    # [R4/invalida]
    assert file_name_check('this_is_valid.wow') == 'No'


def test_g20_r4():
    # [R4/invalida]
    assert file_name_check('this_is_valid.txtexe') == 'No'


def test_g21_r4():
    # [R4/invalida]
    assert file_name_check('I563_Yes3.txtt') == 'No'


def test_g22_r4():
    # [R4/invalida]
    assert file_name_check('s.') == 'No'


def test_g23_r4():
    # [R4/invalida]
    assert file_name_check('a.TXT') == 'No'


def test_g24_r4():
    # [R4/invalida]
    assert file_name_check('a.ex') == 'No'


def test_g25_r5():
    # [R5/fronteira]
    assert file_name_check('MY16FILE3.exe') == 'Yes'


def test_g26_r5():
    # [R5/invalida]
    assert file_name_check('His12FILE94.exe') == 'No'


def test_g27_r5():
    # [R5/fronteira]
    assert file_name_check('I563_No.exe') == 'Yes'


def test_g28_r5():
    # [R5/normal]
    assert file_name_check('Is3youfault.txt') == 'Yes'


def test_g29_r5():
    # [R5/fronteira]
    assert file_name_check('a1b2c3d4.dll') == 'No'


def test_g30_r5():
    # [R5/fronteira]
    assert file_name_check('a123.txt') == 'Yes'
