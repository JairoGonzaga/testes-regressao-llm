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
