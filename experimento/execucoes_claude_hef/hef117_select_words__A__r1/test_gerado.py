import pytest
from alvo import select_words


# R1 — Retorna, na ordem de aparição, as palavras que contêm exatamente n consoantes.

def test_r1_exemplo_little_com_4_consoantes():
    assert select_words("Mary had a little lamb", 4) == ["little"]


def test_r1_exemplo_mary_e_lamb_com_3_consoantes():
    assert select_words("Mary had a little lamb", 3) == ["Mary", "lamb"]


def test_r1_nenhuma_palavra_com_n_consoantes_retorna_lista_vazia():
    assert select_words("simple white space", 2) == []


def test_r1_exemplo_world_com_4_consoantes():
    assert select_words("Hello world", 4) == ["world"]


def test_r1_exemplo_uncle_com_3_consoantes():
    assert select_words("Uncle sam", 3) == ["Uncle"]


def test_r1_preserva_ordem_de_aparicao():
    # Palavras com 1 consoante em ordem: "a" (0), "b" (1), "c" (1)
    assert select_words("bb cc dd", 2) == ["bb", "cc", "dd"]


def test_r1_preserva_capitalizacao_original():
    assert select_words("Mary", 3) == ["Mary"]


# R1 — Entrada vazia retorna lista vazia.

def test_r1_string_vazia_retorna_lista_vazia():
    assert select_words("", 3) == []


def test_r1_string_vazia_com_n_zero_retorna_lista_vazia():
    assert select_words("", 0) == []


# R1 — Consoantes: letras que não são vogais (a, e, i, o, u, maiúsculas ou minúsculas).

def test_r1_vogais_nao_contam_como_consoantes():
    # "aeiou" possui 0 consoantes
    assert select_words("aeiou", 0) == ["aeiou"]


def test_r1_palavra_so_com_vogais_nao_casa_com_n_positivo():
    assert select_words("aeiou", 1) == []


def test_r1_vogais_maiusculas_nao_contam_como_consoantes():
    assert select_words("AEIOU", 0) == ["AEIOU"]


def test_r1_consoantes_maiusculas_sao_contadas():
    # "BCD" possui 3 consoantes
    assert select_words("BCD", 3) == ["BCD"]


# R1 — Valores-limite de n.

def test_r1_n_zero_seleciona_palavras_sem_consoantes():
    assert select_words("Mary had a little lamb", 0) == ["a"]


def test_r1_n_maior_que_qualquer_palavra_retorna_lista_vazia():
    assert select_words("Mary had a little lamb", 100) == []


def test_r1_n_igual_ao_tamanho_da_palavra_com_todas_consoantes():
    assert select_words("bcd fgh", 3) == ["bcd", "fgh"]


# R1 — Palavras são separadas por espaços; várias palavras com o mesmo número de consoantes.

def test_r1_multiplos_espacos_entre_palavras():
    assert select_words("Hello    world", 4) == ["world"]


def test_r1_palavra_unica_que_casa():
    assert select_words("strength", 6) == ["strength"]
