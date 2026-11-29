import pytest
from alvo import same_chars


# R1 — Dois textos têm o mesmo conjunto de caracteres (ignorando repetições e ordem)
# Exemplos oficiais da docstring

def test_r1_exemplo_1_conjuntos_iguais_com_repeticoes_diferentes():
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc') is True


def test_r1_exemplo_2_s1_contido_em_s0_com_repeticoes():
    assert same_chars('abcd', 'dddddddabc') is True


def test_r1_exemplo_3_simetria_da_regra():
    assert same_chars('dddddddabc', 'abcd') is True


def test_r1_exemplo_4_caractere_extra_em_s0():
    assert same_chars('eabcd', 'dddddddabc') is False


def test_r1_exemplo_5_caractere_extra_em_s1():
    assert same_chars('abcd', 'dddddddabce') is False


def test_r1_exemplo_6_conjuntos_diferentes_por_letra_ausente():
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddddabc') is False


# R1 — Casos de fronteira

def test_r1_textos_identicos_retornam_true():
    assert same_chars('abc', 'abc') is True


def test_r1_ordem_dos_caracteres_nao_importa():
    assert same_chars('abc', 'cba') is True


def test_r1_repeticoes_nao_alteram_o_resultado():
    assert same_chars('a', 'aaaa') is True
    assert same_chars('aaaa', 'a') is True


def test_r1_ambos_vazios_retornam_true():
    assert same_chars('', '') is True


def test_r1_um_vazio_e_outro_nao_retorna_false():
    assert same_chars('', 'a') is False
    assert same_chars('a', '') is False


def test_r1_caractere_unico_diferente_retorna_false():
    assert same_chars('a', 'b') is False


def test_r1_caracteres_com_mesmo_conjunto_mas_outro_caractere_faltando():
    assert same_chars('abc', 'abcd') is False
    assert same_chars('abcd', 'abc') is False
