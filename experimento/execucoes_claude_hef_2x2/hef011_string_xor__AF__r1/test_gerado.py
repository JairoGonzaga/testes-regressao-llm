import pytest
from alvo import string_xor


# R1 — XOR binário bit a bit de duas strings de 1s e 0s, resultado como string.

def test_r1_exemplo_da_docstring():
    assert string_xor('010', '110') == '100'


def test_r1_xor_de_bits_iguais_resulta_zero():
    assert string_xor('1111', '1111') == '0000'
    assert string_xor('0000', '0000') == '0000'


def test_r1_xor_de_bits_diferentes_resulta_um():
    assert string_xor('0000', '1111') == '1111'
    assert string_xor('1111', '0000') == '1111'


def test_r1_xor_com_zero_mantem_o_outro_operando():
    assert string_xor('1011', '0000') == '1011'
    assert string_xor('0000', '1011') == '1011'


def test_r1_xor_com_um_inverte_o_outro_operando():
    assert string_xor('1011', '1111') == '0100'
    assert string_xor('1111', '1011') == '0100'


def test_r1_xor_e_comutativo():
    assert string_xor('1101', '0110') == string_xor('0110', '1101')


def test_r1_xor_com_si_mesmo_resulta_zeros():
    assert string_xor('10101', '10101') == '00000'


def test_r1_resultado_preserva_o_comprimento_das_entradas_iguais():
    resultado = string_xor('101010', '010101')
    assert len(resultado) == 6
    assert resultado == '111111'


def test_r1_resultado_contem_apenas_zeros_e_uns():
    resultado = string_xor('1100101', '0011010')
    assert set(resultado) <= {'0', '1'}


def test_r1_resultado_e_do_tipo_str():
    assert isinstance(string_xor('01', '10'), str)


def test_r1_entrada_de_um_unico_bit():
    assert string_xor('0', '0') == '0'
    assert string_xor('0', '1') == '1'
    assert string_xor('1', '0') == '1'
    assert string_xor('1', '1') == '0'


def test_r1_xor_de_cadeias_longas():
    a = '1' * 50 + '0' * 50
    b = '0' * 50 + '1' * 50
    assert string_xor(a, b) == '1' * 100
