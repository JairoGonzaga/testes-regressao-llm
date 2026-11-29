import pytest
from alvo import select_words


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring (comportamento principal)
# ---------------------------------------------------------------------------

def test_r1_exemplo_little_com_4_consoantes():
    assert select_words("Mary had a little lamb", 4) == ["little"]


def test_r1_exemplo_mary_e_lamb_com_3_consoantes():
    assert select_words("Mary had a little lamb", 3) == ["Mary", "lamb"]


def test_r1_exemplo_sem_palavras_correspondentes():
    assert select_words("simple white space", 2) == []


def test_r1_exemplo_world_com_4_consoantes():
    assert select_words("Hello world", 4) == ["world"]


def test_r1_exemplo_uncle_com_3_consoantes():
    assert select_words("Uncle sam", 3) == ["Uncle"]


# ---------------------------------------------------------------------------
# R1 - Entrada vazia: deve retornar lista vazia
# ---------------------------------------------------------------------------

def test_r1_string_vazia_retorna_lista_vazia():
    assert select_words("", 0) == []


def test_r1_string_vazia_com_n_positivo_retorna_lista_vazia():
    assert select_words("", 3) == []


def test_r1_string_somente_espacos_retorna_lista_vazia():
    assert select_words("     ", 1) == []


# ---------------------------------------------------------------------------
# R1 - Ordem de aparecimento das palavras preservada
# ---------------------------------------------------------------------------

def test_r1_ordem_das_palavras_preservada():
    # "bcd" (3 consoantes), "fgh" (3), "jkl" (3): todas devem aparecer na ordem original
    assert select_words("bcd fgh jkl", 3) == ["bcd", "fgh", "jkl"]


def test_r1_ordem_nao_alfabetica_preservada():
    assert select_words("zzz aaa mmm", 3) == ["zzz", "mmm"]


# ---------------------------------------------------------------------------
# R1 - Contagem de consoantes: vogais excluídas (a, e, i, o, u)
# ---------------------------------------------------------------------------

def test_r1_palavra_so_com_vogais_tem_zero_consoantes():
    assert select_words("aeiou", 0) == ["aeiou"]


def test_r1_palavra_so_com_vogais_nao_casa_com_n_positivo():
    assert select_words("aeiou", 1) == []


def test_r1_vogais_maiusculas_nao_contam_como_consoantes():
    # "AEIOU" -> 0 consoantes (lower() é aplicado antes da comparação)
    assert select_words("AEIOU", 0) == ["AEIOU"]


def test_r1_mistura_maiusculas_minusculas_vogais_nao_contam():
    assert select_words("AeIoU", 0) == ["AeIoU"]


def test_r1_consoantes_maiusculas_sao_contadas():
    # "BCD" -> 3 consoantes
    assert select_words("BCD", 3) == ["BCD"]


def test_r1_consoantes_maiusculas_e_minusculas_sao_contadas():
    assert select_words("BcD", 3) == ["BcD"]


def test_r1_letra_y_conta_como_consoante():
    # "y" não está na lista de vogais, portanto é consoante
    assert select_words("y", 1) == ["y"]


def test_r1_palavra_com_y_conta_y_como_consoante():
    # "rhythm": r,h,y,t,h,m -> 6 consoantes
    assert select_words("rhythm", 6) == ["rhythm"]


# ---------------------------------------------------------------------------
# R1 - Valores-limite de n
# ---------------------------------------------------------------------------

def test_r1_n_zero_seleciona_palavras_so_com_vogais():
    assert select_words("a e i o u bcd", 0) == ["a", "e", "i", "o", "u"]


def test_r1_n_um_acima_do_limite_inferior_seleciona_com_uma_consoante():
    assert select_words("a b ab", 1) == ["b", "ab"]


def test_r1_n_maior_que_qualquer_palavra_retorna_vazio():
    assert select_words("abc def", 100) == []


def test_r1_n_exatamente_igual_ao_tamanho_da_palavra_toda_consoante():
    assert select_words("bcdf", 4) == ["bcdf"]


def test_r1_n_um_abaixo_do_tamanho_nao_seleciona():
    assert select_words("bcdf", 3) == []


def test_r1_n_um_acima_do_tamanho_nao_seleciona():
    assert select_words("bcdf", 5) == []


# ---------------------------------------------------------------------------
# R1 - Separação por espaços (s.split())
# ---------------------------------------------------------------------------

def test_r1_espacos_multiplos_entre_palavras_sao_ignorados():
    assert select_words("bcd    fgh", 3) == ["bcd", "fgh"]


def test_r1_espacos_no_inicio_e_no_fim_sao_ignorados():
    assert select_words("   bcd   ", 3) == ["bcd"]


def test_r1_palavra_unica_sem_espacos():
    assert select_words("bcd", 3) == ["bcd"]


def test_r1_palavra_unica_nao_correspondente():
    assert select_words("bcd", 2) == []


# ---------------------------------------------------------------------------
# R1 - Casos de borda com palavras de um caractere
# ---------------------------------------------------------------------------

def test_r1_palavra_de_um_caractere_consoante():
    assert select_words("b", 1) == ["b"]


def test_r1_palavra_de_um_caractere_vogal():
    assert select_words("a", 0) == ["a"]


def test_r1_palavra_de_um_caractere_consoante_com_n_zero_nao_seleciona():
    assert select_words("b", 0) == []


# ---------------------------------------------------------------------------
# R1 - Retorno do tipo lista
# ---------------------------------------------------------------------------

def test_r1_retorno_e_lista():
    assert isinstance(select_words("Mary had a little lamb", 4), list)


def test_r1_retorno_vazio_e_lista():
    assert isinstance(select_words("", 0), list)
