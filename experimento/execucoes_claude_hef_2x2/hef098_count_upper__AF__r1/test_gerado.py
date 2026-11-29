import pytest
from alvo import count_upper


# R1 — Conta vogais maiúsculas (A, E, I, O, U) em índices pares (0-based)

def test_r1_exemplo_aBCdEf_retorna_1():
    # 'E' está no índice 4 (par) e é vogal maiúscula; 'B' (índice 1) e 'C' (índice 2) não são vogais
    assert count_upper('aBCdEf') == 1


def test_r1_exemplo_abcdefg_retorna_0():
    # Nenhuma vogal maiúscula na string
    assert count_upper('abcdefg') == 0


def test_r1_exemplo_dBBE_retorna_0():
    # 'E' está no índice 3 (ímpar), portanto não é contado
    assert count_upper('dBBE') == 0


def test_r1_string_vazia_retorna_0():
    # Fronteira: string sem caracteres não possui índices pares com vogais
    assert count_upper('') == 0


def test_r1_um_caractere_vogal_maiuscula_no_indice_0_retorna_1():
    # Fronteira: único caractere, índice 0 (par), vogal maiúscula
    assert count_upper('A') == 1


def test_r1_um_caractere_vogal_maiuscula_nao_conta_se_nao_for_vogal():
    # Fronteira: único caractere consoante maiúscula no índice 0
    assert count_upper('B') == 0


def test_r1_vogal_maiuscula_em_indice_impar_nao_conta():
    # Índice 1 (ímpar): 'A' não deve ser contado
    assert count_upper('bA') == 0


def test_r1_todas_vogais_maiusculas_em_indices_pares():
    # 'AEIOU' tem vogais nos índices 0..4; pares são 0, 2, 4 -> 3 vogais contadas? Todas são vogais:
    # índices pares 0 (A), 2 (I), 4 (U) -> 3
    assert count_upper('AEIOU') == 3


def test_r1_vogais_maiusculas_apenas_em_indices_impares():
    # Vogais maiúsculas em índices 1 (E) e 3 (O): nenhuma em índice par
    assert count_upper('xEyO') == 0


def test_r1_vogal_minuscula_em_indice_par_nao_conta():
    # Apenas vogais MAIÚSCULAS são contadas; 'a' minúscula no índice 0 não conta
    assert count_upper('abcde') == 0


def test_r1_mistura_maiusculas_e_minusculas_em_indices_pares():
    # Índices pares: 0 'A' (conta), 2 'i' (minúscula, não conta), 4 'O' (conta) -> 2
    assert count_upper('AbiCO') == 2
