import pytest
from alvo import count_upper


# R1 — Conta vogais maiúsculas (A, E, I, O, U) apenas em índices pares (0, 2, 4, ...)


# --- Exemplos da docstring ---

def test_r1_exemplo_aBCdEf_retorna_1():
    # 'a' (idx 0, minúscula), 'C' (idx 2, consoante), 'E' (idx 4, vogal maiúscula) -> 1
    assert count_upper('aBCdEf') == 1


def test_r1_exemplo_abcdefg_retorna_0():
    assert count_upper('abcdefg') == 0


def test_r1_exemplo_dBBE_retorna_0():
    # 'd' (idx 0), 'B' (idx 2) -> nenhuma vogal em índice par; 'E' está no índice 3 (ímpar)
    assert count_upper('dBBE') == 0


# --- Caminhos do laço: string vazia e tamanhos pequenos ---

def test_r1_string_vazia_retorna_0():
    # laço não executa nenhuma iteração
    assert count_upper('') == 0


def test_r1_um_caractere_vogal_maiuscula_retorna_1():
    # apenas índice 0 (par) é examinado
    assert count_upper('A') == 1


def test_r1_um_caractere_vogal_minuscula_retorna_0():
    assert count_upper('a') == 0


def test_r1_um_caractere_consoante_maiuscula_retorna_0():
    assert count_upper('B') == 0


def test_r1_dois_caracteres_so_indice_0_e_examinado():
    # índice 0 é par; índice 1 é ímpar e ignorado
    assert count_upper('AE') == 1
    assert count_upper('EA') == 1


def test_r1_dois_caracteres_vogal_no_indice_1_ignorada():
    assert count_upper('aE') == 0


# --- Limites de índice: pares vs. ímpares ---

def test_r1_vogal_em_indice_par_zero_conta():
    assert count_upper('Ab') == 1


def test_r1_vogal_em_indice_impar_um_nao_conta():
    assert count_upper('bA') == 0


def test_r1_vogal_em_indice_par_dois_conta():
    assert count_upper('bcA') == 1


def test_r1_vogal_em_indice_impar_tres_nao_conta():
    assert count_upper('bcdA') == 0


def test_r1_vogal_em_indice_par_quatro_conta():
    assert count_upper('bcdeA') == 1


def test_r1_vogal_em_indice_impar_cinco_nao_conta():
    assert count_upper('bcdeeA') == 0


# --- Cada vogal maiúscula individualmente (ramo "in 'AEIOU'") ---

@pytest.mark.parametrize("vogal", ["A", "E", "I", "O", "U"])
def test_r1_cada_vogal_maiuscula_em_indice_par_conta(vogal):
    assert count_upper(vogal) == 1


@pytest.mark.parametrize("vogal", ["a", "e", "i", "o", "u"])
def test_r1_cada_vogal_minuscula_em_indice_par_nao_conta(vogal):
    assert count_upper(vogal) == 0


@pytest.mark.parametrize("consoante", ["B", "C", "D", "Z", "Y", "W"])
def test_r1_consoantes_maiusculas_nao_contam(consoante):
    assert count_upper(consoante) == 0


@pytest.mark.parametrize("caractere", ["1", "9", "!", "@", " ", "_", "ÁÉ", "ç"])
def test_r1_nao_letras_e_acentuadas_nao_contam(caractere):
    # 'ÁÉ' tem 2 caracteres; 'Á' está no índice 0 (par) mas não está em "AEIOU"
    assert count_upper(caractere) == 0


def test_r1_vogais_acentuadas_maiusculas_nao_contam():
    assert count_upper('ÁÉÍÓÚ') == 0


# --- Comparação case-sensitive ---

def test_r1_mistura_minuscula_e_maiuscula_em_indices_pares():
    # índices pares: 0='a'(não), 2='E'(sim), 4='i'(não), 6='O'(sim) -> 2
    assert count_upper('aBEdiFOg') == 2


def test_r1_todas_maiusculas_em_indices_pares_contam_todas():
    # 'AEIOU' tem índices 0..4; pares: 0,2,4 -> 'A','I','U' -> 3
    assert count_upper('AEIOU') == 3


def test_r1_todas_vogais_maiusculas_em_string_longa():
    # 'AEIOUAEIOU' (10 chars): pares 0,2,4,6,8 -> A,I,U,A,I -> 5
    assert count_upper('AEIOUAEIOU') == 5


# --- Strings longas / padrões repetidos ---

def test_r1_padrao_repetido_com_vogais_em_todos_os_pares():
    # 'AxAxAx...' -> todos os índices pares são 'A'
    s = 'AxAxAxAxAx'  # len 10, pares: 0,2,4,6,8 -> 5
    assert count_upper(s) == 5




def test_r1_string_longa_sem_vogais_maiusculas_retorna_0():
    assert count_upper('bcdfgh' * 10) == 0


def test_r1_string_longa_com_vogais_maiusculas_em_pares_espalhadas():
    s = 'A' + 'b' * 9 + 'E' + 'c' * 9 + 'I'  # índices 0, 10, 20 -> todos pares
    assert count_upper(s) == 3


# --- Entradas inválidas ---

def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        count_upper(None)


def test_r1_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        count_upper(123)


def test_r1_lista_de_caracteres_funciona_como_sequencia():
    # o código apenas indexa e usa 'in' em string; lista de 1 char funciona
    assert count_upper(['A', 'b', 'E']) == 2
