import pytest
from alvo import string_xor


# R1 — XOR binário bit a bit de duas strings de 0s e 1s, retornando string.


def test_r1_exemplo_da_docstring():
    assert string_xor('010', '110') == '100'


def test_r1_ambos_zeros_resulta_zero():
    assert string_xor('0', '0') == '0'


def test_r1_ambos_uns_resulta_zero():
    assert string_xor('1', '1') == '0'


def test_r1_zero_e_um_resulta_um():
    assert string_xor('0', '1') == '1'


def test_r1_um_e_zero_resulta_um():
    assert string_xor('1', '0') == '1'


def test_r1_todos_bits_iguais_resultam_zeros():
    assert string_xor('1111', '1111') == '0000'


def test_r1_todos_bits_diferentes_resultam_uns():
    assert string_xor('0000', '1111') == '1111'


def test_r1_padrao_alternado():
    assert string_xor('1010', '0101') == '1111'


def test_r1_padrao_alternado_com_mesmo_padrao():
    assert string_xor('1010', '1010') == '0000'


def test_r1_xor_com_zeros_preserva_entrada():
    assert string_xor('10110', '00000') == '10110'


def test_r1_xor_com_uns_inverte_entrada():
    assert string_xor('10110', '11111') == '01001'


def test_r1_xor_e_comutativo():
    assert string_xor('0110', '1011') == string_xor('1011', '0110')


def test_r1_xor_com_si_mesmo_resulta_zeros():
    assert string_xor('101101', '101101') == '000000'


def test_r1_tamanho_do_resultado_igual_ao_da_entrada():
    assert len(string_xor('110010', '011101')) == 6


def test_r1_string_longa():
    a = '1100' * 25
    b = '1010' * 25
    assert string_xor(a, b) == '0110' * 25


# R1 (caso-limite de tamanho): strings vazias.

def test_r1_strings_vazias_resultam_string_vazia():
    assert string_xor('', '') == ''


# R1 (caso-limite de tamanho): zip() trunca no menor tamanho.

def test_r1_a_maior_que_b_trunca_no_tamanho_de_b():
    assert string_xor('1111', '10') == '01'


def test_r1_b_maior_que_a_trunca_no_tamanho_de_a():
    assert string_xor('10', '1111') == '01'


def test_r1_a_vazia_com_b_nao_vazia_resulta_vazio():
    assert string_xor('', '1010') == ''


def test_r1_b_vazia_com_a_nao_vazia_resulta_vazio():
    assert string_xor('1010', '') == ''


# R1 (entradas fora do domínio): o código não valida; caracteres
# diferentes de '0' e '1' caem no ramo else e produzem '1' quando diferentes.

def test_r1_caractere_invalido_diferente_de_zero_e_um_resulta_um():
    assert string_xor('2', '0') == '1'


def test_r1_dois_caracteres_invalidos_iguais_resultam_zero():
    assert string_xor('x', 'x') == '0'


def test_r1_caracteres_invalidos_diferentes_resultam_um():
    assert string_xor('a', 'b') == '1'


def test_r1_espaco_em_uma_entrada_resulta_um_quando_outra_e_zero():
    assert string_xor(' ', '0') == '1'
