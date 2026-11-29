import pytest
from alvo import words_in_sentence


# ---------------------------------------------------------------------------
# R1 - Exemplos da especificação
# ---------------------------------------------------------------------------

def test_r1_exemplo_1_this_is_a_test():
    assert words_in_sentence("This is a test") == "is"


def test_r1_exemplo_2_lets_go_for_swimming():
    assert words_in_sentence("lets go for swimming") == "go for"


# ---------------------------------------------------------------------------
# R1 - Caminho do if len(word) == 1 (palavra de tamanho 1 é incluída)
# Obs.: len 1 -> flg = 1, mas só entra se flg == 0 ou len == 2, portanto é excluída.
# ---------------------------------------------------------------------------

def test_r1_palavra_de_tamanho_1_e_excluida():
    assert words_in_sentence("a") == ""


def test_r1_tamanho_1_excluido_entre_palavras_validas():
    assert words_in_sentence("a is b") == "is"


# ---------------------------------------------------------------------------
# R1 - Tamanho 2 (primo) é sempre incluído, mesmo com laço vazio
# ---------------------------------------------------------------------------

def test_r1_palavra_de_tamanho_2_incluida():
    assert words_in_sentence("ab") == "ab"




# ---------------------------------------------------------------------------
# R1 - Tamanho 3 (primo): laço range(2,3) testa i=2, 3 % 2 != 0 -> incluída
# ---------------------------------------------------------------------------

def test_r1_palavra_de_tamanho_3_incluida():
    assert words_in_sentence("cat") == "cat"


# ---------------------------------------------------------------------------
# R1 - Tamanho 4 (composto): 4 % 2 == 0 -> excluída
# ---------------------------------------------------------------------------

def test_r1_palavra_de_tamanho_4_excluida():
    assert words_in_sentence("test") == ""


# ---------------------------------------------------------------------------
# R1 - Tamanho 5 (primo): incluída
# ---------------------------------------------------------------------------

def test_r1_palavra_de_tamanho_5_incluida():
    assert words_in_sentence("hello") == "hello"


# ---------------------------------------------------------------------------
# R1 - Tamanho 6 (composto): excluída
# ---------------------------------------------------------------------------

def test_r1_palavra_de_tamanho_6_excluida():
    assert words_in_sentence("senten") == ""


# ---------------------------------------------------------------------------
# R1 - Tamanho 7 (primo): incluída
# ---------------------------------------------------------------------------

def test_r1_palavra_de_tamanho_7_incluida():
    assert words_in_sentence("swimmin") == "swimmin"


# ---------------------------------------------------------------------------
# R1 - Tamanho 8 (composto): excluída
# ---------------------------------------------------------------------------

def test_r1_palavra_de_tamanho_8_excluida():
    assert words_in_sentence("elephant") == ""


# ---------------------------------------------------------------------------
# R1 - Tamanho 9 (composto, divisível por 3): excluída
# ---------------------------------------------------------------------------

def test_r1_palavra_de_tamanho_9_excluida():
    assert words_in_sentence("beautiful") == ""


# ---------------------------------------------------------------------------
# R1 - Tamanho 11 (primo, maior que sqrt): incluída
# ---------------------------------------------------------------------------

def test_r1_palavra_de_tamanho_11_incluida():
    assert words_in_sentence("abcdefghijk") == "abcdefghijk"


# ---------------------------------------------------------------------------
# R1 - Tamanho 12 (composto): excluída
# ---------------------------------------------------------------------------

def test_r1_palavra_de_tamanho_12_excluida():
    assert words_in_sentence("abcdefghijkl") == ""


# ---------------------------------------------------------------------------
# R1 - Preservação da ordem original das palavras
# ---------------------------------------------------------------------------



def test_r1_ordem_nao_e_reordenada_por_tamanho():
    assert words_in_sentence("hello cat ab") == "hello cat ab"


# ---------------------------------------------------------------------------
# R1 - Nenhuma palavra válida -> string vazia
# ---------------------------------------------------------------------------

def test_r1_nenhuma_palavra_valida_retorna_string_vazia():
    assert words_in_sentence("test abcd efgh") == ""


# ---------------------------------------------------------------------------
# R1 - Todas as palavras válidas -> sentença preservada
# ---------------------------------------------------------------------------

def test_r1_todas_palavras_validas():
    assert words_in_sentence("cat hello ab") == "cat hello ab"


# ---------------------------------------------------------------------------
# R1 - Espaços múltiplos e extremos (split() ignora espaços extras)
# ---------------------------------------------------------------------------

def test_r1_espacos_multiplos_entre_palavras_sao_normalizados():
    assert words_in_sentence("cat    hello") == "cat hello"


def test_r1_espacos_nas_extremidades_sao_ignorados():
    assert words_in_sentence("   cat hello   ") == "cat hello"


def test_r1_somente_espacos_retorna_string_vazia():
    assert words_in_sentence("     ") == ""


# ---------------------------------------------------------------------------
# R1 - Entrada vazia (fora das constraints, comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_entrada_vazia_retorna_string_vazia():
    assert words_in_sentence("") == ""


# ---------------------------------------------------------------------------
# R1 - Letras maiúsculas e minúsculas são tratadas igualmente
# ---------------------------------------------------------------------------

def test_r1_maiusculas_e_minusculas_nao_alteram_resultado():
    assert words_in_sentence("THIS Is A TEST") == "Is"


# ---------------------------------------------------------------------------
# R1 - Limite superior: sentença de 100 caracteres
# ---------------------------------------------------------------------------



def test_r1_limite_100_caracteres_somente_palavras_compostas():
    sentence = " ".join(["abcd"] * 20)  # 20*4 + 19 = 99 chars
    assert len(sentence) == 99
    assert words_in_sentence(sentence) == ""


# ---------------------------------------------------------------------------
# R1 - Palavras de tamanho primo grande
# ---------------------------------------------------------------------------

def test_r1_palavra_de_tamanho_13_incluida():
    assert words_in_sentence("abcdefghijklm") == "abcdefghijklm"


def test_r1_palavra_de_tamanho_15_excluida():
    assert words_in_sentence("abcdefghijklmno") == ""
