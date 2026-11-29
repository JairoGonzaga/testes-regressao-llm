import pytest
from alvo import decode_shift, encode_shift


# R1 — decode_shift recebe uma string codificada por encode_shift e retorna a
# string decodificada (inverso de encode_shift: desloca cada caractere 5 posições
# para trás no alfabeto minúsculo, com aritmética modular de 26 letras).


def test_r1_decodifica_palavra_simples():
    # encode_shift("abc") -> "fgh"; decode deve voltar para "abc"
    assert decode_shift("fgh") == "abc"


def test_r1_decodifica_saida_de_encode_shift():
    original = "hello"
    assert decode_shift(encode_shift(original)) == original


def test_r1_decodifica_alfabeto_completo():
    original = "abcdefghijklmnopqrstuvwxyz"
    assert decode_shift(encode_shift(original)) == original


def test_r1_fronteira_letra_a_codificada_como_f():
    # 'a' + 5 = 'f'; decodificar 'f' deve dar 'a' (início do alfabeto)
    assert decode_shift("f") == "a"


def test_r1_fronteira_letra_z_com_wraparound():
    # 'z' codificado é 'e'; decodificar 'e' deve dar 'z' (wrap-around)
    assert decode_shift("e") == "z"


def test_r1_fronteira_letras_do_wraparound():
    # 'v'..'z' codificam para 'a'..'e'; a decodificação deve inverter o wrap-around
    assert decode_shift("abcde") == "vwxyz"


def test_r1_string_vazia_retorna_vazia():
    assert decode_shift("") == ""


def test_r1_decodifica_string_com_todas_as_letras_codificadas():
    # Verifica decodificação de cada letra individualmente em relação ao encode
    for ch in "abcdefghijklmnopqrstuvwxyz":
        assert decode_shift(encode_shift(ch)) == ch


def test_r1_decodifica_multiplas_palavras_em_sequencia():
    original = "thequickbrownfox"
    assert decode_shift(encode_shift(original)) == original


def test_r1_decodifica_com_repeticoes():
    original = "aaaaazzzzz"
    assert decode_shift(encode_shift(original)) == original
