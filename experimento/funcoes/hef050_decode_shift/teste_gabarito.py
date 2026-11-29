"""Casos do gabarito (gerado por verificar_gabarito.py)."""

import math

import pytest

from alvo import decode_shift


def test_g1_r1():
    # [R1/normal]
    assert decode_shift('xzlbdhynylpurte') == 'sugwyctitgkpmoz'


def test_g2_r1():
    # [R1/normal]
    assert decode_shift('eunhbjuwmqxxwrmoxnxe') == 'zpicweprhlssrmhjsisz'


def test_g3_r1():
    # [R1/normal]
    assert decode_shift('vtbqpjbwestzyqkosse') == 'qowlkewrznoutlfjnnz'


def test_g4_r1():
    # [R1/normal]
    assert decode_shift('epvgwimjspndeduz') == 'zkqbrdhenkiyzypu'


def test_g5_r1():
    # [R1/normal]
    assert decode_shift('bdkbsaxxrroiygcsghy') == 'wyfwnvssmmjdtbxnbct'


def test_g6_r1():
    # [R1/normal]
    assert decode_shift('gqaxptamyjumsrnixsc') == 'blvskovhtephnmidsnx'


def test_g7_r1():
    # [R1/normal]
    assert decode_shift('joslyjbbudtsrxevsg') == 'ejngtewwpyonmszqnb'


def test_g8_r1():
    # [R1/normal]
    assert decode_shift('wkkhrnccypgawvwzee') == 'rffcmixxtkbvrqruzz'


def test_g9_r1():
    # [R1/normal]
    assert decode_shift('ktcucsvbinlnihz') == 'foxpxnqwdigidcu'


def test_g10_r1():
    # [R1/normal]
    assert decode_shift('mezmnyguatyqrusy') == 'hzuhitbpvotlmpnt'


def test_g11_r1():
    # [R1/normal]
    assert decode_shift('blojjxxptkso') == 'wgjeesskofnj'


def test_g12_r1():
    # [R1/normal]
    assert decode_shift('tnjxkusufoniwub') == 'oiesfpnpajidrpw'


def test_g13_r1():
    # [R1/normal]
    assert decode_shift('sscqfgokjryxvrdzkmg') == 'nnxlabjfemtsqmyufhb'


def test_g14_r1():
    # [R1/normal]
    assert decode_shift('gfjgijpzzkqghs') == 'baebdekuuflbcn'


def test_g15_r1():
    # [R1/normal]
    assert decode_shift('ftkbuzvkagglnkyx') == 'aofwpuqfvbbgifts'


def test_g16_r1():
    # [R1/normal]
    assert decode_shift('fggcjtroltguezfumbz') == 'abbxeomjgobpzuaphwu'


def test_g17_r1():
    # [R1/normal]
    assert decode_shift('qqqxspiictmntq') == 'lllsnkddxohiol'


def test_g18_r1():
    # [R1/normal]
    assert decode_shift('rlxysxugpu') == 'mgstnspbkp'


def test_g19_r1():
    # [R1/normal]
    assert decode_shift('sbsorkaabeyotczztf') == 'nwnjmfvvwztjoxuuoa'


def test_g20_r1():
    # [R1/normal]
    assert decode_shift('ghxmeqambgerws') == 'bcshzlvhwbzmrn'


def test_g21_r1():
    # [R1/normal]
    assert decode_shift('wokcoijsupycovuoej') == 'rjfxjdenpktxjqpjze'


def test_g22_r1():
    # [R1/normal]
    assert decode_shift('ujecdjwfupvezjmjk') == 'pezxyerapkqzuehef'


def test_g23_r1():
    # [R1/normal]
    assert decode_shift('ridfskvemlcqbr') == 'mdyanfqzhgxlwm'


def test_g24_r1():
    # [R1/normal]
    assert decode_shift('zmgwewzysgcikrq') == 'uhbrzrutnbxdfml'


def test_g25_r1():
    # [R1/normal]
    assert decode_shift('pfqymhfaolvrkfgx') == 'kalthcavjgqmfabs'


def test_g26_r1():
    # [R1/normal]
    assert decode_shift('xjuxtojdbcqjewbovc') == 'sepsojeywxlezrwjqx'


def test_g27_r1():
    # [R1/normal]
    assert decode_shift('spqdvhmyxrysfd') == 'nklyqchtsmtnay'


def test_g28_r1():
    # [R1/normal]
    assert decode_shift('qlngsnsciazfx') == 'lgibninxdvuas'


def test_g29_r1():
    # [R1/normal]
    assert decode_shift('bnkvgmtquxlv') == 'wifqbholpsgq'


def test_g30_r1():
    # [R1/normal]
    assert decode_shift('xpnwufeaupczpxpecn') == 'skirpazvpkxukskzxi'
