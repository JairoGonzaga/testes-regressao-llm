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


# ---- testes adicionais (rodada 1) ----
import pytest

from alvo import decode_cyclic, encode_cyclic


# R1: decode_cyclic(s) desfaz encode_cyclic(s).
# Estes testes fixam valores concretos e exercitam o número de grupos
# (laço de agrupamento) em tamanhos que não são múltiplos de 3.


def test_r1_encode_valor_fixo_grupo_completo_unico():
    # Valor atual: um grupo de 3 é rotacionado à esquerda.
    assert encode_cyclic("abc") == "bca"


def test_r1_encode_valor_fixo_dois_grupos_completos():
    assert encode_cyclic("abcdef") == "bcaefd"


def test_r1_encode_valor_fixo_grupo_completo_mais_um_caractere():
    # Tamanho 4: último grupo tem 1 caractere e não é rotacionado.
    assert encode_cyclic("abcd") == "bcad"


def test_r1_encode_valor_fixo_grupo_completo_mais_dois_caracteres():
    # Tamanho 5: último grupo tem 2 caracteres e não é rotacionado.
    assert encode_cyclic("abcde") == "bcade"


def test_r1_encode_valor_fixo_tres_grupos_com_resto():
    # Tamanho 7: dois grupos completos + grupo de 1 caractere.
    assert encode_cyclic("abcdefg") == "bcaefdg"


def test_r1_encode_tamanho_multiplo_de_tres_nao_gera_grupo_extra():
    # Tamanho 6 deve produzir exatamente 2 grupos; tamanho 3 exatamente 1.
    assert len(encode_cyclic("abcdef")) == 6
    assert encode_cyclic("abc") == "bca"


def test_r1_encode_nao_descarta_ultimo_grupo_incompleto():
    # Se o laço omitisse o último grupo parcial, o resultado perderia caracteres.
    assert encode_cyclic("abcd") == "bcad"
    assert encode_cyclic("abcde") == "bcade"
    assert encode_cyclic("abcdefg") == "bcaefdg"


def test_r1_encode_nao_cria_grupo_extra_vazio_em_limites():
    # Tamanhos 2, 4 e 7 cruzam limites de múltiplos de 3.
    assert encode_cyclic("ab") == "ab"
    assert encode_cyclic("abcd") == "bcad"
    assert encode_cyclic("abcdefg") == "bcaefdg"


def test_r1_decode_valor_fixo_grupo_completo_unico():
    # decode("bca") == "abc" (rotação à direita de cada grupo de 3).
    assert decode_cyclic("bca") == "abc"


def test_r1_decode_valor_fixo_dois_grupos_completos():
    assert decode_cyclic("bcaefd") == "abcdef"


def test_r1_decode_valor_fixo_grupo_completo_mais_um_caractere():
    assert decode_cyclic("bcad") == "abcd"


def test_r1_decode_valor_fixo_grupo_completo_mais_dois_caracteres():
    assert decode_cyclic("bcade") == "abcde"


def test_r1_decode_valor_fixo_tres_grupos_com_resto():
    assert decode_cyclic("bcaefdg") == "abcdefg"


def test_r1_roundtrip_tamanhos_que_exercitam_numero_de_grupos():
    # Tamanhos 1..10 cobrem todos os restos módulo 3 com vários grupos.
    for n in range(1, 11):
        s = "".join(chr(ord("a") + i) for i in range(n))
        assert decode_cyclic(encode_cyclic(s)) == s, f"falhou para n={n}"


def test_r1_roundtrip_tamanho_doze_muitos_grupos():
    s = "abcdefghijkl"
    assert decode_cyclic(encode_cyclic(s)) == s
    assert len(encode_cyclic(s)) == len(s)


# ---- testes adicionais (rodada 2) ----
import math

import pytest

from alvo import decode_cyclic, encode_cyclic


def _oraculo_encode(s: str) -> str:
    # Oráculo independente: número de grupos = ceil(len/3); cada grupo completo rotaciona.
    n_grupos = math.ceil(len(s) / 3)
    partes = []
    for i in range(n_grupos):
        g = s[3 * i:3 * i + 3]
        partes.append(g[1:] + g[0] if len(g) == 3 else g)
    return "".join(partes)


def test_r1_encode_igual_ao_oraculo_ceil_para_tamanhos_0_a_15():
    for n in range(0, 16):
        s = "".join(chr(ord("a") + (i % 26)) for i in range(n))
        assert encode_cyclic(s) == _oraculo_encode(s), f"divergiu para n={n}"


def test_r1_encode_preserva_comprimento_da_entrada():
    # Nenhum grupo extra pode acrescentar ou remover caracteres.
    for n in range(0, 16):
        s = "x" * n
        assert len(encode_cyclic(s)) == n, f"comprimento alterado para n={n}"




def test_r1_encode_grupo_extra_nao_altera_saida_em_multiplo_de_tres():
    # Verifica explicitamente que a saída para len=3k é a concatenação
    # de exatamente k grupos rotacionados, sem partes extras.
    for k in range(1, 6):
        s = "".join(chr(ord("a") + i) for i in range(3 * k))
        esperado = "".join(s[3 * i + 1:3 * i + 3] + s[3 * i] for i in range(k))
        assert encode_cyclic(s) == esperado, f"falhou para k={k}"




def test_r1_decode_preserva_comprimento_da_entrada():
    for n in range(0, 16):
        s = "y" * n
        assert len(decode_cyclic(s)) == n, f"comprimento alterado para n={n}"




def test_r1_roundtrip_valores_grandes_cobrem_muitos_grupos():
    s = "".join(chr(ord("a") + (i % 26)) for i in range(100))
    assert decode_cyclic(encode_cyclic(s)) == s
    assert len(encode_cyclic(s)) == 100
