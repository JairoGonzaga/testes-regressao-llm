import pytest

from alvo import decode_cyclic, encode_cyclic


# R1: decode_cyclic(s) desfaz encode_cyclic(s) e retorna a string decodificada.
# O código atual implementa decode como encode_cyclic(encode_cyclic(s)),
# pois aplicar a rotação três vezes restaura o grupo original.


def test_r1_roundtrip_grupo_completo_abc():
    # Um grupo de exatamente 3 caracteres: encode uma vez, decode restaura.
    assert decode_cyclic(encode_cyclic("abc")) == "abc"


def test_r1_decode_de_string_codificada_conhecida():
    # encode_cyclic("abc") == "bca"; decode deve voltar a "abc".
    assert decode_cyclic("bca") == "abc"




def test_r1_decode_string_vazia():
    # Caminho sem grupos: lista vazia, retorno "".
    assert decode_cyclic("") == ""
    assert encode_cyclic("") == ""


def test_r1_decode_string_de_um_caractere():
    # Grupo com len < 3 não é rotacionado; decode mantém o caractere.
    assert decode_cyclic("a") == "a"
    assert decode_cyclic(encode_cyclic("a")) == "a"


def test_r1_decode_string_de_dois_caracteres():
    # Grupo final com len == 2 não é rotacionado.
    assert decode_cyclic("ab") == "ab"
    assert decode_cyclic(encode_cyclic("ab")) == "ab"


def test_r1_roundtrip_tamanho_multiplo_de_tres_mais_um():
    # Tamanho 4: um grupo completo + grupo incompleto de 1 caractere.
    s = "abcd"
    assert decode_cyclic(encode_cyclic(s)) == s


def test_r1_roundtrip_tamanho_multiplo_de_tres_mais_dois():
    # Tamanho 5: um grupo completo + grupo incompleto de 2 caracteres.
    s = "abcde"
    assert decode_cyclic(encode_cyclic(s)) == s


def test_r1_roundtrip_multiplos_grupos_completos():
    # Tamanho 6 e 9: múltiplos grupos completos.
    assert decode_cyclic(encode_cyclic("abcdef")) == "abcdef"
    assert decode_cyclic(encode_cyclic("abcdefghi")) == "abcdefghi"


def test_r1_roundtrip_valores_limite_de_tamanho():
    # Valores-limite em torno dos múltiplos de 3 (2, 3, 4, 5, 6, 7 caracteres).
    for n in range(0, 8):
        s = "".join(chr(ord("a") + i) for i in range(n))
        assert decode_cyclic(encode_cyclic(s)) == s, f"falhou para n={n}"


def test_r1_roundtrip_mesmo_caractere_repetido():
    # Grupos com caracteres iguais devem ser preservados.
    assert decode_cyclic(encode_cyclic("aaa")) == "aaa"
    assert decode_cyclic(encode_cyclic("aaaaaa")) == "aaaaaa"


def test_r1_roundtrip_caracteres_especiais_e_unicode():
    assert decode_cyclic(encode_cyclic("a b!c")) == "a b!c"
    assert decode_cyclic(encode_cyclic("çãõé")) == "çãõé"


def test_r1_roundtrip_digitos_e_maiusculas():
    assert decode_cyclic(encode_cyclic("ABC123xyz")) == "ABC123xyz"




def test_r1_decode_nao_altera_entrada_de_comprimento_nao_codificado_arbitrario():
    # Entrada arbitrária: o comportamento atual é aplicar encode duas vezes.
    s = "xyz"
    assert decode_cyclic(s) == encode_cyclic(encode_cyclic(s))


def test_r1_decode_tipo_invalido_levanta_erro():
    # Entrada não-string: encode_cyclic usa len() e fatiamento, então falha.
    with pytest.raises(TypeError):
        decode_cyclic(None)
    with pytest.raises(TypeError):
        decode_cyclic(123)
