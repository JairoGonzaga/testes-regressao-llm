import pytest
from alvo import string_xor


# ---------------------------------------------------------------------------
# R1 — XOR binário bit a bit de duas strings de '0' e '1', retornando string
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    assert string_xor('010', '110') == '100'


def test_r1_xor_iguais_resulta_zeros():
    assert string_xor('1111', '1111') == '0000'


def test_r1_xor_iguais_zeros_resulta_zeros():
    assert string_xor('0000', '0000') == '0000'


def test_r1_xor_opostos_resulta_uns():
    assert string_xor('0000', '1111') == '1111'


def test_r1_xor_opostos_inverso_resulta_uns():
    assert string_xor('1111', '0000') == '1111'


def test_r1_xor_um_bit_igual_zero():
    # Ramo i == j -> '0'
    assert string_xor('0', '0') == '0'


def test_r1_xor_um_bit_igual_um():
    # Ramo i == j -> '0' com bits '1'
    assert string_xor('1', '1') == '0'


def test_r1_xor_um_bit_diferente_zero_um():
    # Ramo else -> '1'
    assert string_xor('0', '1') == '1'


def test_r1_xor_um_bit_diferente_um_zero():
    # Ramo else -> '1'
    assert string_xor('1', '0') == '1'


def test_r1_xor_alternado():
    assert string_xor('0101', '1010') == '1111'


def test_r1_xor_alternado_mesmo_padrao():
    assert string_xor('0101', '0101') == '0000'


def test_r1_xor_mistura_combinacoes():
    # Cobre os quatro pares (0,0), (0,1), (1,0), (1,1) em posições distintas
    assert string_xor('0011', '0101') == '0110'


def test_r1_xor_resultado_e_string():
    resultado = string_xor('101', '011')
    assert isinstance(resultado, str)


def test_r1_xor_comprimento_do_resultado_igual_ao_menor_input_mesmo_tamanho():
    # Strings de mesmo tamanho: resultado tem o mesmo comprimento
    assert len(string_xor('10101', '01010')) == 5


def test_r1_xor_comutativo():
    # XOR é comutativo: f(a, b) == f(b, a)
    assert string_xor('1100', '1010') == string_xor('1010', '1100')


def test_r1_xor_com_si_mesmo_resulta_zeros():
    entrada = '110010'
    assert string_xor(entrada, entrada) == '000000'


def test_r1_xor_com_zeros_preserva_valor():
    # a XOR 0... == a
    assert string_xor('1011', '0000') == '1011'


def test_r1_xor_com_uns_inverte_valor():
    # a XOR 1... == NOT a
    assert string_xor('1011', '1111') == '0100'


def test_r1_xor_strings_longas():
    a = '1010' * 8
    b = '0110' * 8
    esperado = '1100' * 8
    assert string_xor(a, b) == esperado


# ---------------------------------------------------------------------------
# R1 (limites de tamanho) — comportamento de zip com entradas de tamanhos
# diferentes e com entradas vazias
# ---------------------------------------------------------------------------

def test_r1_entradas_vazias_resultam_string_vazia():
    assert string_xor('', '') == ''


def test_r1_primeira_vazia_resulta_string_vazia():
    # zip trunca no menor: sem pares, resultado vazio
    assert string_xor('', '1010') == ''


def test_r1_segunda_vazia_resulta_string_vazia():
    assert string_xor('1010', '') == ''


def test_r1_tamanhos_diferentes_trunca_no_menor_primeira_menor():
    # zip considera apenas os 2 primeiros pares: ('1','1'), ('0','0')
    assert string_xor('10', '1100') == '00'


def test_r1_tamanhos_diferentes_trunca_no_menor_segunda_menor():
    # zip considera apenas os 2 primeiros pares: ('1','1'), ('1','0')
    assert string_xor('1100', '10') == '01'


def test_r1_tamanhos_diferentes_um_caractere_contra_muitos():
    assert string_xor('1', '1010') == '0'


def test_r1_tamanhos_diferentes_muitos_contra_um_caractere():
    assert string_xor('1010', '1') == '0'


# ---------------------------------------------------------------------------
# R1 (entradas fora do domínio binário) — comportamento atual do código
# ---------------------------------------------------------------------------

def test_r1_caractere_fora_do_dominio_iguais_resulta_zero():
    # 'a' == 'a' -> ramo '0'
    assert string_xor('a', 'a') == '0'


def test_r1_caractere_fora_do_dominio_diferentes_resulta_um():
    # 'a' != '0' -> ramo '1'
    assert string_xor('a', '0') == '1'


def test_r1_caractere_fora_do_dominio_com_digito_dois():
    # '2' != '0' e '2' != '1' -> ramo '1' contra '0'; '2' == '2' -> '0'
    assert string_xor('2', '2') == '0'
    assert string_xor('2', '0') == '1'


def test_r1_espacos_tratados_como_caracteres_distintos():
    assert string_xor(' ', ' ') == '0'
    assert string_xor(' ', '1') == '1'


def test_r1_string_com_mistura_binario_e_nao_binario():
    # '0' vs '0' -> '0'; 'x' vs '1' -> '1'; '1' vs 'x' -> '1'
    assert string_xor('0x1', '0 1') == '011'
