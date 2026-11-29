"""Testes de regressão para decode_shift (módulo alvo).

Fixam o comportamento atual: decode_shift desfaz o deslocamento de +5
aplicado por encode_shift, operando apenas sobre letras minúsculas 'a'-'z'
via aritmética modular de 26 posições.
"""

import string

import pytest

from alvo import decode_shift, encode_shift


# ---------------------------------------------------------------------------
# R1 — decode_shift recebe string codificada por encode_shift e devolve a
#      string decodificada.
# ---------------------------------------------------------------------------


def test_r1_decodifica_palavra_simples():
    # encode_shift("hello") == "mjqqt"
    assert decode_shift("mjqqt") == "hello"


def test_r1_decodifica_string_vazia():
    assert decode_shift("") == ""


def test_r1_decodifica_string_de_um_caractere():
    assert decode_shift("f") == "a"


def test_r1_roundtrip_encode_depois_decode_retorna_original():
    original = "thequickbrownfox"
    assert decode_shift(encode_shift(original)) == original


def test_r1_roundtrip_decode_depois_encode_retorna_original():
    codificado = "mjqqt"
    assert encode_shift(decode_shift(codificado)) == codificado


# ---------------------------------------------------------------------------
# R1 — valores-limite do alfabeto: início e fim de 'a'-'z'.
# A aritmética modular faz 'a'-5 e 'e'-5 darem a fronteira de volta ao fim.
# ---------------------------------------------------------------------------


def test_r1_limite_inferior_a_envolve_para_v():
    # 'a' (97) - 5 = 92 -> (92 - 97) % 26 = 21 -> 'v'
    assert decode_shift("a") == "v"


def test_r1_limite_inferior_b_envolve_para_w():
    assert decode_shift("b") == "w"


def test_r1_limite_inferior_e_envolve_para_z():
    # 'e' é o último caractere cujo deslocamento de -5 cai em 'z' via wrap
    assert decode_shift("e") == "z"


def test_r1_limite_f_primeiro_sem_wrap():
    # 'f' - 5 = 'a': primeiro caractere que não envolve
    assert decode_shift("f") == "a"


def test_r1_limite_superior_z_sem_wrap():
    assert decode_shift("z") == "u"


def test_r1_alfabeto_completo_minusculo():
    alfabeto = string.ascii_lowercase
    esperado = "".join(
        chr(((ord(ch) - 5 - ord("a")) % 26) + ord("a")) for ch in alfabeto
    )
    assert decode_shift(alfabeto) == esperado
    assert decode_shift(alfabeto) == "vwxyzabcdefghijklmnopqrstu"


def test_r1_cada_letra_individual_mapeia_para_valor_fixo():
    esperado = {
        "a": "v", "b": "w", "c": "x", "d": "y", "e": "z",
        "f": "a", "g": "b", "h": "c", "i": "d", "j": "e",
        "k": "f", "l": "g", "m": "h", "n": "i", "o": "j",
        "p": "k", "q": "l", "r": "m", "s": "n", "t": "o",
        "u": "p", "v": "q", "w": "r", "x": "s", "y": "t", "z": "u",
    }
    for entrada, saida in esperado.items():
        assert decode_shift(entrada) == saida, f"falhou para {entrada!r}"


# ---------------------------------------------------------------------------
# R1 — caracteres fora de 'a'-'z' também passam pela fórmula (sem validação).
# Fixam o comportamento atual, inclusive para entradas "inválidas".
# ---------------------------------------------------------------------------


def test_r1_maiusculas_sao_deslocadas_pela_formula():
    # 'A' (65) - 5 - 97 = -37 -> % 26 = 15 -> + 97 = 112 -> 'p'
    assert decode_shift("A") == "p"


def test_r1_digitos_sao_deslocados_pela_formula():
    # '0' (48) - 5 - 97 = -54 -> % 26 = 24 -> + 97 = 121 -> 'y'
    assert decode_shift("0") == "y"


def test_r1_espaco_e_deslocado_pela_formula():
    # ' ' (32) - 5 - 97 = -70 -> % 26 = 10 -> + 97 = 107 -> 'k'
    assert decode_shift(" ") == "k"


def test_r1_mistura_letras_e_nao_letras_preserva_ordem():
    entrada = "a b1Z"
    esperado = "".join(
        chr(((ord(ch) - 5 - ord("a")) % 26) + ord("a")) for ch in entrada
    )
    assert decode_shift(entrada) == esperado


def test_r1_caractere_unicode_nao_ascii_e_tratado_pela_formula():
    # 'é' (233) - 5 - 97 = 131 -> % 26 = 1 -> + 97 = 98 -> 'b'
    assert decode_shift("é") == "b"


def test_r1_nao_gera_caracteres_fora_do_intervalo_minusculo_para_letras():
    for ch in string.ascii_lowercase:
        resultado = decode_shift(ch)
        assert len(resultado) == 1
        assert "a" <= resultado <= "z"


# ---------------------------------------------------------------------------
# R1 — tipos de entrada: a função itera sobre a string; entradas não-str
# geram erro (comportamento atual).
# ---------------------------------------------------------------------------


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        decode_shift(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        decode_shift(123)


def test_r1_entrada_lista_de_strings_levanta_type_error():
    # join sobre lista de caracteres funciona, mas ord() de lista falha
    with pytest.raises(TypeError):
        decode_shift(["a", "b"])


def test_r1_tamanho_da_saida_igual_ao_da_entrada():
    entrada = "qwertyuiopasdfghjklzxcvbnm"
    assert len(decode_shift(entrada)) == len(entrada)
