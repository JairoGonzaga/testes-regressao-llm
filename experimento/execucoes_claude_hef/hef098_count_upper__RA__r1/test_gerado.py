import pytest
from alvo import count_upper


# R1 — Conta apenas vogais maiúsculas (A, E, I, O, U) em índices pares (0, 2, 4, ...)

# Exemplos da docstring
def test_r1_docstring_exemplo_aBCdEf_retorna_1():
    assert count_upper('aBCdEf') == 1


def test_r1_docstring_exemplo_abcdefg_retorna_0():
    assert count_upper('abcdefg') == 0


def test_r1_docstring_exemplo_dBBE_retorna_0():
    assert count_upper('dBBE') == 0


# Caminho: string vazia (laço não executa)
def test_r1_string_vazia_retorna_0():
    assert count_upper('') == 0


# Caminho: string de um caractere
def test_r1_um_caractere_vogal_maiuscula_no_indice_0_retorna_1():
    assert count_upper('A') == 1


def test_r1_um_caractere_consoante_maiuscula_retorna_0():
    assert count_upper('B') == 0


def test_r1_um_caractere_vogal_minuscula_retorna_0():
    assert count_upper('a') == 0


# Caminho: vogal maiúscula em índice par (condição verdadeira)
@pytest.mark.parametrize("vogal", ["A", "E", "I", "O", "U"])
def test_r1_cada_vogal_maiuscula_em_indice_par_e_contada(vogal):
    assert count_upper(vogal) == 1


# Caminho: vogal maiúscula em índice ímpar (não deve contar)
@pytest.mark.parametrize("s, esperado", [
    ("bA", 0),
    ("bAb", 0),
    ("xEx", 0),
    ("bIbO", 0),
])
def test_r1_vogal_maiuscula_em_indice_impar_nao_e_contada(s, esperado):
    assert count_upper(s) == esperado


# Caminho: vogal maiúscula em índice par logo após índice ímpar não-vogal
def test_r1_vogal_maiuscula_em_indice_par_apos_consoante_e_contada():
    # índices: 0='B'(par), 1='A'(ímpar), 2='E'(par) -> conta só 'E'
    assert count_upper('BAE') == 1


# Limites do laço: índices pares e ímpares ao final da string
def test_r1_vogal_no_ultimo_indice_par_e_contada():
    # comprimento 5 -> último índice par é 4
    assert count_upper('bcdeA') == 1


def test_r1_vogal_no_ultimo_indice_impar_nao_e_contada():
    # comprimento 4 -> último índice é 3 (ímpar)
    assert count_upper('bcdE') == 0


def test_r1_vogal_no_ultimo_indice_par_com_comprimento_par_nao_existe():
    # comprimento 2 -> índices 0 e 1; 'E' está em 1 (ímpar)
    assert count_upper('bE') == 0


# Múltiplas vogais maiúsculas em índices pares
def test_r1_multiplas_vogais_maiusculas_em_indices_pares_sao_contadas():
    # índices 0,2,4 -> 'A','I','U'
    assert count_upper('AxIxU') == 3


def test_r1_todas_as_posicoes_pares_com_vogais_maiusculas():
    assert count_upper('AEIOU') == 3  # índices 0,2,4 = 'A','I','U'


# Mistura de vogais minúsculas e maiúsculas (só maiúsculas contam)
def test_r1_vogais_minusculas_em_indices_pares_nao_sao_contadas():
    assert count_upper('aeiou') == 0


def test_r1_mistura_maiusculas_e_minusculas_em_indices_pares():
    # índices pares: 0='a'(não), 2='E'(sim), 4='i'(não)
    assert count_upper('aBEdi') == 1


# Consoantes maiúsculas em índices pares não contam
def test_r1_consoantes_maiusculas_em_indices_pares_nao_sao_contadas():
    assert count_upper('BCDFG') == 0


# Caracteres não alfabéticos
def test_r1_digitos_e_simbolos_nao_contam():
    assert count_upper('1!2@3#') == 0


def test_r1_espacos_nao_contam():
    assert count_upper('     ') == 0


def test_r1_vogal_maiuscula_acentuada_nao_conta():
    # 'Á' não está em "AEIOU" -> não é contada
    assert count_upper('Á') == 0


# Entradas inválidas: o código não as trata explicitamente
def test_r1_entrada_none_levanta_TypeError():
    with pytest.raises(TypeError):
        count_upper(None)


def test_r1_entrada_inteiro_levanta_TypeError():
    with pytest.raises(TypeError):
        count_upper(123)


# Comportamento com string longa e padrão repetido
def test_r1_padrao_repetido_longo():
    # índices pares: 0,2,4,... ; 'A' em par, 'A' em ímpar alternado
    s = "AB" * 50  # 100 caracteres; 'A' sempre em índice par
    assert count_upper(s) == 50


def test_r1_padrao_repetido_longo_com_vogal_em_impar():
    s = "BA" * 50  # 'A' sempre em índice ímpar
    assert count_upper(s) == 0
