"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import decode_cyclic


def test_g1_r1():
    # [R1/normal]
    assert decode_cyclic('rywjbalwtorbldix') == 'wryajbtlwborildx'


def test_g2_r1():
    # [R1/normal]
    assert decode_cyclic('malnnkfopotcqctn') == 'lmaknnpfocottqcn'


def test_g3_r1():
    # [R1/normal]
    assert decode_cyclic('rqojzyzqqxlnpsza') == 'orqyjzqzqnxlzpsa'


def test_g4_r1():
    # [R1/normal]
    assert decode_cyclic('otnwcofbfqhkg') == 'notowcffbkqhg'


def test_g5_r1():
    # [R1/normal]
    assert decode_cyclic('owmodnuvbjivag') == 'mownodbuvvjiag'


def test_g6_r1():
    # [R1/normal]
    assert decode_cyclic('iohbpufectgsjwkqacp') == 'hioubpcfestgkjwcqap'


def test_g7_r1():
    # [R1/normal]
    assert decode_cyclic('osngorbyqze') == 'nosrgoqbyze'


def test_g8_r1():
    # [R1/normal]
    assert decode_cyclic('zvupvhzskhjv') == 'uzvhpvkzsvhj'


def test_g9_r1():
    # [R1/normal]
    assert decode_cyclic('cvjgqwuscltiuvx') == 'jcvwgqcusiltxuv'


def test_g10_r1():
    # [R1/normal]
    assert decode_cyclic('ulkwxkfgtw') == 'kulkwxtfgw'


def test_g11_r1():
    # [R1/normal]
    assert decode_cyclic('xrusbuwrqvivk') == 'uxrusbqwrvvik'


def test_g12_r1():
    # [R1/normal]
    assert decode_cyclic('ywjxbibszguvojms') == 'jywixbzbsvgumojs'


def test_g13_r1():
    # [R1/normal]
    assert decode_cyclic('bkcsjnepypuyiqudrn') == 'cbknsjyepypuuiqndr'


def test_g14_r1():
    # [R1/normal]
    assert decode_cyclic('voyoesuiyhb') == 'yvosoeyuihb'


def test_g15_r1():
    # [R1/normal]
    assert decode_cyclic('vyxalspioypnuvdwd') == 'xvysalopinypduvwd'


def test_g16_r1():
    # [R1/normal]
    assert decode_cyclic('pzhcsnwhoci') == 'hpzncsowhci'


def test_g17_r1():
    # [R1/normal]
    assert decode_cyclic('alzubwreky') == 'zalwubkrey'


def test_g18_r1():
    # [R1/normal]
    assert decode_cyclic('gvuaxsycvlxtqidfgy') == 'ugvsaxvyctlxdqiyfg'


def test_g19_r1():
    # [R1/normal]
    assert decode_cyclic('tydvpogiozlf') == 'dtyovpogifzl'


def test_g20_r1():
    # [R1/normal]
    assert decode_cyclic('pgxwxjnxomhblszdq') == 'xpgjwxonxbmhzlsdq'


def test_g21_r1():
    # [R1/normal]
    assert decode_cyclic('kplnddsffbhmolzrhvb') == 'lkpdndfsfmbhzolvrhb'


def test_g22_r1():
    # [R1/normal]
    assert decode_cyclic('dnuzjuidmhhflp') == 'udnuzjmidfhhlp'


def test_g23_r1():
    # [R1/normal]
    assert decode_cyclic('zolgwkovqgvqzrq') == 'lzokgwqovqgvqzr'


def test_g24_r1():
    # [R1/normal]
    assert decode_cyclic('yurxrgbmywpgxclmgkpq') == 'ryugxrybmgwplxckmgpq'


def test_g25_r1():
    # [R1/normal]
    assert decode_cyclic('jzdjklcxcokf') == 'djzljkccxfok'


def test_g26_r1():
    # [R1/normal]
    assert decode_cyclic('uqcwluilapeilpr') == 'cuquwlailiperlp'


def test_g27_r1():
    # [R1/normal]
    assert decode_cyclic('sugqxldvhjwui') == 'gsulqxhdvujwi'


def test_g28_r1():
    # [R1/normal]
    assert decode_cyclic('qvlpfscrthsnlt') == 'lqvspftcrnhslt'


def test_g29_r1():
    # [R1/normal]
    assert decode_cyclic('wdscohuoefgptz') == 'swdhcoeuopfgtz'


def test_g30_r1():
    # [R1/normal]
    assert decode_cyclic('recwownqutzrvtgw') == 'crewwounqrtzgvtw'
