"""Testes de regressão para select_words (HumanEval/117 - HumanEvalFix)."""

import pytest

from alvo import select_words


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_little_com_4_consoantes():
    assert select_words("Mary had a little lamb", 4) == ["little"]


def test_r1_exemplo_mary_e_lamb_com_3_consoantes():
    assert select_words("Mary had a little lamb", 3) == ["Mary", "lamb"]


def test_r1_exemplo_sem_palavras_correspondentes():
    assert select_words("simple white space", 2) == []


def test_r1_exemplo_hello_world_com_4_consoantes():
    assert select_words("Hello world", 4) == ["world"]


def test_r1_exemplo_uncle_sam_com_3_consoantes():
    assert select_words("Uncle sam", 3) == ["Uncle"]


# ---------------------------------------------------------------------------
# R1 - Entrada vazia retorna lista vazia
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_lista_vazia():
    assert select_words("", 0) == []


def test_r1_string_vazia_com_n_positivo_retorna_lista_vazia():
    assert select_words("", 3) == []


def test_r1_apenas_espacos_retorna_lista_vazia():
    assert select_words("     ", 1) == []


# ---------------------------------------------------------------------------
# R1 - Caminho do laço externo: split() e ordem de aparecimento
# ---------------------------------------------------------------------------

def test_r1_preserva_ordem_de_aparecimento():
    assert select_words("bcd fgh jkl", 3) == ["bcd", "fgh", "jkl"]


def test_r1_palavras_repetidas_sao_todas_incluidas():
    assert select_words("bcd bcd bcd", 3) == ["bcd", "bcd", "bcd"]


def test_r1_split_ignora_espacos_multiplos_e_nas_bordas():
    assert select_words("  bcd    fgh  ", 3) == ["bcd", "fgh"]




def test_r1_palavra_unica_que_nao_satisfaz():
    assert select_words("strength", 5) == []


# ---------------------------------------------------------------------------
# R1 - Contagem de consoantes: if word[i].lower() not in vogais
# ---------------------------------------------------------------------------

def test_r1_palavra_so_de_vogais_tem_zero_consoantes():
    assert select_words("aeiou", 0) == ["aeiou"]


def test_r1_palavra_so_de_vogais_nao_casa_com_1():
    assert select_words("aeiou", 1) == []


def test_r1_vogais_maiusculas_nao_contam_como_consoantes():
    assert select_words("AEIOU", 0) == ["AEIOU"]


def test_r1_mistura_maiusculas_e_minusculas_de_vogais():
    assert select_words("AeIoU", 0) == ["AeIoU"]


def test_r1_consoantes_maiusculas_sao_contadas():
    assert select_words("BCD", 3) == ["BCD"]


def test_r1_consoantes_mistas_maiusculas_minusculas():
    assert select_words("BcD", 3) == ["BcD"]


def test_r1_palavra_com_todas_as_vogais_minusculas_e_consoantes_separadas():
    # "banana": b,n,n -> 3 consoantes
    assert select_words("banana", 3) == ["banana"]
    assert select_words("banana", 2) == []


def test_r1_todas_as_cinco_vogais_sao_excluidas_da_contagem():
    # "education": d,c,t,n -> 4 consoantes (e,u,a,i,o são vogais)
    assert select_words("education", 4) == ["education"]


def test_r1_letra_y_e_tratada_como_consoante():
    # "rhythm": r,h,y,t,h,m -> 6 consoantes
    assert select_words("rhythm", 6) == ["rhythm"]
    assert select_words("rhythm", 5) == []


# ---------------------------------------------------------------------------
# R1 - Valores-limite de n (comparação if n_consonants == n)
# ---------------------------------------------------------------------------

def test_r1_n_zero_seleciona_palavras_so_de_vogais():
    assert select_words("aa ee bc", 0) == ["aa", "ee"]


def test_r1_n_zero_sem_palavras_so_de_vogais_retorna_vazio():
    assert select_words("bc dd", 0) == []


def test_r1_n_maior_que_tamanho_da_palavra_nao_casa():
    assert select_words("bcd", 4) == []


def test_r1_n_igual_ao_tamanho_da_palavra_com_todas_consoantes():
    assert select_words("bcd", 3) == ["bcd"]


def test_r1_n_um_menos_que_consoantes_nao_casa():
    assert select_words("bcd", 2) == []


def test_r1_n_um_mais_que_consoantes_nao_casa():
    assert select_words("bcd", 4) == []


def test_r1_n_negativo_nunca_casa():
    assert select_words("bcd aeiou", -1) == []


def test_r1_n_muito_grande_nunca_casa():
    assert select_words("bcd aeiou", 10**6) == []


# ---------------------------------------------------------------------------
# R1 - Caracteres de texto: apenas letras e espaços (premissa da docstring)
# ---------------------------------------------------------------------------

def test_r1_uma_unica_letra_consoante():
    assert select_words("b", 1) == ["b"]


def test_r1_uma_unica_letra_vogal():
    assert select_words("a", 0) == ["a"]


def test_r1_uma_unica_letra_vogal_nao_casa_com_1():
    assert select_words("a", 1) == []


# ---------------------------------------------------------------------------
# R1 - Tipos de entrada inválidos (comportamento atual: falha por AttributeError)
# ---------------------------------------------------------------------------

def test_r1_s_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        select_words(None, 1)


def test_r1_s_inteiro_levanta_attribute_error():
    with pytest.raises(AttributeError):
        select_words(123, 1)


def test_r1_s_lista_levanta_attribute_error():
    with pytest.raises(AttributeError):
        select_words(["bcd"], 3)


def test_r1_n_nao_inteiro_nunca_casa_mas_nao_levanta():
    # n é comparado por igualdade; string nunca é igual a int
    assert select_words("bcd", "3") == []


def test_r1_n_none_nunca_casa_mas_nao_levanta():
    assert select_words("bcd", None) == []


def test_r1_n_float_equivalente_a_inteiro_casa():
    # 3.0 == 3 em Python, então a comparação casa
    assert select_words("bcd", 3.0) == ["bcd"]


def test_r1_n_float_nao_inteiro_nao_casa():
    assert select_words("bcd", 3.5) == []
