import pytest
from alvo import is_happy


# ---------------------------------------------------------------------------
# R1 — Uma string é "happy" se tiver comprimento >= 3 e cada três letras
# consecutivas forem distintas (s[i], s[i+1], s[i+2] duas a duas diferentes).
# ---------------------------------------------------------------------------


# Caminho: len(s) < 3 -> retorna False (limite inferior: 0, 1, 2 | 3 entra no laço)

def test_r1_comprimento_zero_retorna_false():
    assert is_happy("") is False


def test_r1_comprimento_um_retorna_false():
    assert is_happy("a") is False


def test_r1_comprimento_dois_retorna_false():
    assert is_happy("ab") is False


def test_r1_comprimento_dois_iguais_retorna_false():
    assert is_happy("aa") is False


# Limite exato len(s) == 3 (primeiro comprimento que entra no laço)

def test_r1_comprimento_tres_distintos_retorna_true():
    assert is_happy("adb") is True


def test_r1_comprimento_tres_distintos_xyz_retorna_true():
    assert is_happy("xyz") is True


def test_r1_comprimento_tres_xyy_retorna_false():
    assert is_happy("xyy") is False


# Comparação s[i] == s[i+1] (primeiro operador do or)

def test_r1_primeiros_dois_iguais_retorna_false():
    assert is_happy("aab") is False


def test_r1_ultimos_dois_iguais_retorna_false():
    assert is_happy("xyy") is False


# Comparação s[i+1] == s[i+2] (segundo operador do or)

def test_r1_segundo_e_terceiro_iguais_em_janela_inicial_retorna_false():
    assert is_happy("xyy") is False


def test_r1_segundo_e_terceiro_iguais_em_janela_posterior_retorna_false():
    assert is_happy("abcdd") is False


# Comparação s[i] == s[i+2] (terceiro operador do or)

def test_r1_primeiro_e_terceiro_iguais_retorna_false():
    assert is_happy("aba") is False


def test_r1_primeiro_e_terceiro_iguais_em_janela_posterior_retorna_false():
    assert is_happy("abcdbd") is False


# Janela com repetição a distância >= 3 não invalida (apenas janelas de 3)

def test_r1_repeticao_a_distancia_tres_retorna_true():
    assert is_happy("abca") is True


def test_r1_repeticao_a_distancia_maior_retorna_true():
    assert is_happy("abcdeaf") is True


# Caminho: laço percorre todas as janelas e retorna True ao final

def test_r1_string_longa_todas_janelas_distintas_retorna_true():
    assert is_happy("abcdefghij") is True


def test_r1_string_longa_com_janela_invalida_no_meio_retorna_false():
    assert is_happy("abcdefggh") is False


def test_r1_string_longa_com_janela_invalida_no_fim_retorna_false():
    assert is_happy("abcdefgh" + "hh") is False


# Exemplos da docstring (R1)

@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ("a", False),
        ("aa", False),
        ("abcd", True),
        ("aabb", False),
        ("adb", True),
        ("xyy", False),
    ],
)
def test_r1_exemplos_da_docstring(entrada, esperado):
    assert is_happy(entrada) is esperado


# Caracteres não alfabéticos e maiúsculas são tratados como caracteres comuns

def test_r1_digitos_distintos_retorna_true():
    assert is_happy("123") is True


def test_r1_digitos_com_repeticao_retorna_false():
    assert is_happy("121") is False




def test_r1_espacos_sao_caracteres_comuns():
    assert is_happy("a a") is False
    assert is_happy("a b") is True


# Entradas inválidas: o código não valida tipo; apenas len() e indexação são usados.
# None levanta TypeError ao chamar len().

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        is_happy(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        is_happy(123)
