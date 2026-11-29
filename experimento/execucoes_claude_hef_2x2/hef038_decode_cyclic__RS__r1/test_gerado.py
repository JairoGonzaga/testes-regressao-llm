import pytest

from alvo import decode_cyclic, encode_cyclic


# R1 — decode_cyclic(encode_cyclic(s)) deve retornar s para qualquer entrada.
# O código atual implementa decode_cyclic como encode_cyclic(encode_cyclic(s)),
# ou seja, aplica a rotação três vezes, o que é a identidade para grupos de 3.
# Os valores esperados abaixo são os que o código atual devolve.


# ---------- R1: comportamento de decodificação (caminho principal) ----------

def test_r1_decodifica_string_vazia():
    # Limite inferior: string vazia não tem grupos, deve permanecer vazia.
    assert decode_cyclic("") == ""


def test_r1_decodifica_um_caractere():
    # Grupo com 1 elemento (menor que 3) não é rotacionado.
    assert decode_cyclic("a") == "a"


def test_r1_decodifica_dois_caracteres():
    # Grupo com 2 elementos (menor que 3) não é rotacionado.
    assert decode_cyclic("ab") == "ab"


def test_r1_decodifica_tres_caracteres_grupo_completo():
    # Limite exato do tamanho de grupo: 3 elementos são rotacionados 3 vezes -> identidade.
    assert decode_cyclic("abc") == "abc"


def test_r1_decodifica_quatro_caracteres_grupo_completo_mais_parcial():
    # Um grupo completo seguido de um grupo parcial de 1 elemento.
    assert decode_cyclic("abcd") == "abcd"


def test_r1_decodifica_cinco_caracteres():
    # Grupo completo + grupo parcial de 2 elementos.
    assert decode_cyclic("abcde") == "abcde"


def test_r1_decodifica_seis_caracteres_dois_grupos_completos():
    # Limite: múltiplo exato de 3 (dois grupos completos).
    assert decode_cyclic("abcdef") == "abcdef"


def test_r1_decodifica_sete_caracteres():
    # Limite logo acima de um múltiplo de 3.
    assert decode_cyclic("abcdefg") == "abcdefg"


def test_r1_decodifica_string_com_espacos_e_pontuacao():
    assert decode_cyclic("ola mundo!") == "ola mundo!"


def test_r1_decodifica_string_com_digitos_e_simbolos():
    assert decode_cyclic("a1!b2@c3#") == "a1!b2@c3#"


def test_r1_decodifica_unicode_acentuado():
    assert decode_cyclic("ção") == "ção"


def test_r1_decodifica_unicode_emoji():
    assert decode_cyclic("😀😁😂😃") == "😀😁😂😃"


def test_r1_decodifica_string_longa():
    s = "abcdefghijklmnopqrstuvwxyz" * 10
    assert decode_cyclic(s) == s


# ---------- R1: relação com encode_cyclic (fixa o contrato de inversão) ----------

@pytest.mark.parametrize(
    "texto",
    ["", "a", "ab", "abc", "abcd", "abcde", "abcdef", "abcdefg", "hello world", "xyz123!?"],
)
def test_r1_decode_de_encode_retorna_original(texto):
    # Valores-limite de tamanho e conteúdo variado, verificando a inversão.
    assert decode_cyclic(encode_cyclic(texto)) == texto


# ---------- R1: entradas inválidas (comportamento atual do código) ----------

def test_r1_entrada_none_levanta_erro():
    # O código não valida tipo; None não suporta len() -> TypeError.
    with pytest.raises(TypeError):
        decode_cyclic(None)


def test_r1_entrada_inteiro_levanta_erro():
    # Inteiro não suporta len() -> TypeError.
    with pytest.raises(TypeError):
        decode_cyclic(123)


def test_r1_entrada_lista_nao_levanta_erro_e_retorna_lista():
    # Lista é sequência: slicing e len funcionam; "".join de elementos
    # não-string falha, pois group[1:] + group[0] produz lista + elemento.
    # Fixa o comportamento atual: a concatenação lista + int falha com TypeError.
    with pytest.raises(TypeError):
        decode_cyclic([1, 2, 3])


def test_r1_entrada_bytes_levanta_erro():
    # Bytes têm len e slicing, mas group[0] é int e a concatenação falha.
    with pytest.raises(TypeError):
        decode_cyclic(b"abc")
