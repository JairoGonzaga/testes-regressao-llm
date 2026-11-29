import pytest
from alvo import decode_cyclic, encode_cyclic


# R1 — decode_cyclic recebe uma string codificada por encode_cyclic e devolve a string decodificada.
# A decodificação deve ser a inversa de encode_cyclic: aplicar decode_cyclic ao resultado
# de encode_cyclic deve devolver a string original.


def test_r1_roundtrip_grupo_completo_de_tres_caracteres():
    original = "abc"
    assert decode_cyclic(encode_cyclic(original)) == original


def test_r1_roundtrip_multiplos_grupos_completos():
    original = "abcdefghi"
    assert decode_cyclic(encode_cyclic(original)) == original


def test_r1_roundtrip_com_grupo_final_incompleto_de_um_caractere():
    original = "abcd"
    assert decode_cyclic(encode_cyclic(original)) == original


def test_r1_roundtrip_com_grupo_final_incompleto_de_dois_caracteres():
    original = "abcde"
    assert decode_cyclic(encode_cyclic(original)) == original


def test_r1_roundtrip_string_com_um_unico_caractere():
    original = "x"
    assert decode_cyclic(encode_cyclic(original)) == original


def test_r1_roundtrip_string_com_dois_caracteres():
    original = "xy"
    assert decode_cyclic(encode_cyclic(original)) == original


def test_r1_roundtrip_string_vazia():
    original = ""
    assert decode_cyclic(encode_cyclic(original)) == original


def test_r1_roundtrip_com_espacos_e_pontuacao():
    original = "Olá, mundo! 123"
    assert decode_cyclic(encode_cyclic(original)) == original


def test_r1_roundtrip_com_caracteres_unicode():
    original = "çã€😀ñéü日本語"
    assert decode_cyclic(encode_cyclic(original)) == original


def test_r1_roundtrip_string_longa():
    original = "The quick brown fox jumps over the lazy dog" * 10
    assert decode_cyclic(encode_cyclic(original)) == original


def test_r1_decode_de_string_vazia_retorna_vazia():
    assert decode_cyclic("") == ""


def test_r1_decode_inverte_a_rotacao_de_um_grupo_de_tres():
    # encode_cyclic("abc") == "bca"; a decodificação deve voltar a "abc".
    assert decode_cyclic("bca") == "abc"


def test_r1_decode_grupo_final_incompleto_permanece_inalterado():
    # encode_cyclic("abcd") == "bcad"; o grupo final "d" não é rotacionado.
    assert decode_cyclic("bcad") == "abcd"
