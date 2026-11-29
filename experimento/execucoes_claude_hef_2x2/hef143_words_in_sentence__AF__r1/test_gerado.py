import pytest
from alvo import words_in_sentence


# R1 — Retorna as palavras cujo comprimento é primo, na ordem original,
# separadas por espaço.

def test_r1_exemplo_1_retorna_apenas_palavra_de_comprimento_primo():
    # "This"(4), "is"(2), "a"(1), "test"(4) -> apenas "is" (2 é primo)
    assert words_in_sentence("This is a test") == "is"


def test_r1_exemplo_2_mantem_ordem_original_entre_palavras_primas():
    # "lets"(4), "go"(2), "for"(3), "swimming"(8) -> "go" e "for"
    assert words_in_sentence("lets go for swimming") == "go for"


def test_r1_palavra_unica_com_comprimento_primo_e_retornada():
    # "abc" tem comprimento 3 (primo)
    assert words_in_sentence("abc") == "abc"


def test_r1_palavra_unica_com_comprimento_nao_primo_gera_resultado_vazio():
    # "abcd" tem comprimento 4 (não primo)
    assert words_in_sentence("abcd") == ""


def test_r1_todas_as_palavras_com_comprimento_primo_sao_mantidas_na_ordem():
    # comprimentos: 2, 3, 5, 7 -> todos primos
    assert words_in_sentence("ab abc abcde abcdefg") == "ab abc abcde abcdefg"


def test_r1_nenhuma_palavra_com_comprimento_primo_gera_string_vazia():
    # comprimentos: 1, 4, 6, 8, 9 -> nenhum primo
    assert words_in_sentence("a abcd abcdef abcdefgh abcdefghi") == ""


def test_r1_palavras_primas_intercaladas_com_nao_primas_preservam_ordem():
    # "one"(3) primo, "four"(4) não, "five"(4) não, "six"(3) primo
    assert words_in_sentence("one four five six") == "one six"


def test_r1_comprimento_1_nao_e_primo_e_e_excluido():
    # "a"(1) não é primo; "bb"(2) é primo
    assert words_in_sentence("a bb") == "bb"


def test_r1_comprimento_2_e_primo_e_e_incluido():
    assert words_in_sentence("ab") == "ab"


def test_r1_comprimento_3_e_primo_e_e_incluido():
    assert words_in_sentence("abc") == "abc"


def test_r1_comprimento_4_nao_e_primo_e_e_excluido():
    assert words_in_sentence("abcd") == ""


def test_r1_comprimento_9_nao_e_primo_e_e_excluido():
    assert words_in_sentence("abcdefghi") == ""


def test_r1_comprimento_11_e_primo_e_e_incluido():
    assert words_in_sentence("abcdefghijk") == "abcdefghijk"


def test_r1_palavra_de_comprimento_maximo_100_com_comprimento_nao_primo_gera_vazio():
    # comprimento 100 não é primo
    sentence = "a" * 100
    assert words_in_sentence(sentence) == ""


def test_r1_entrada_de_comprimento_limite_superior_100_com_palavras_primas():
    # 100 caracteres: "aaaa..." dividido em palavras de comprimento primo (ex.: 97 + espaço + 2)
    sentence = "a" * 97 + " " + "bb"
    assert len(sentence) == 100
    assert words_in_sentence(sentence) == "a" * 97 + " bb"


def test_r1_entrada_de_comprimento_limite_inferior_1_com_letra_unica():
    # comprimento 1: a única palavra tem comprimento 1, não primo
    assert words_in_sentence("a") == ""
