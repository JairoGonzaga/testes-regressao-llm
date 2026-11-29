import pytest
from alvo import is_happy


# R1 — Uma string é "happy" se o comprimento for ao menos 3 e
# cada grupo de 3 letras consecutivas for composto por letras distintas.


# ---------- Caminho: len(s) < 3 (retorno False no if inicial) ----------

def test_r1_string_vazia_retorna_false():
    assert is_happy("") is False


def test_r1_um_caractere_retorna_false():
    assert is_happy("a") is False


def test_r1_dois_caracteres_distintos_retorna_false():
    # Valor-limite: comprimento 2 (logo abaixo do mínimo)
    assert is_happy("ab") is False


def test_r1_dois_caracteres_iguais_retorna_false():
    assert is_happy("aa") is False


# ---------- Valor-limite: comprimento exatamente 3 ----------

def test_r1_tres_caracteres_distintos_retorna_true():
    # Valor-limite: comprimento 3 (mínimo aceito), janela única distinta
    assert is_happy("adb") is True


def test_r1_tres_caracteres_com_primeiro_e_segundo_iguais_retorna_false():
    assert is_happy("aab") is False


def test_r1_tres_caracteres_com_segundo_e_terceiro_iguais_retorna_false():
    # Caso da docstring: xyy => False
    assert is_happy("xyy") is False


def test_r1_tres_caracteres_com_primeiro_e_terceiro_iguais_retorna_false():
    # Ramo s[i] == s[i+2] isolado
    assert is_happy("aba") is False


def test_r1_tres_caracteres_todos_iguais_retorna_false():
    assert is_happy("aaa") is False


# ---------- Laço: janelas subsequentes ----------

def test_r1_quatro_caracteres_distintos_retorna_true():
    # Caso da docstring: abcd => True (duas janelas, ambas válidas)
    assert is_happy("abcd") is True


def test_r1_repeticao_na_segunda_janela_retorna_false():
    # Primeira janela "abc" é válida; segunda "bcb" falha em s[i] == s[i+2]
    assert is_happy("abcb") is False


def test_r1_repeticao_na_ultima_janela_retorna_false():
    # Valor-limite do laço: a última janela (i = len-3) é a que falha
    assert is_happy("abcdcc") is False


def test_r1_repeticao_na_primeira_janela_retorna_false():
    # Retorno antecipado na primeira iteração
    assert is_happy("aabcd") is False


def test_r1_string_longa_sem_repeticao_em_janela_retorna_true():
    assert is_happy("abcdefghij") is True


def test_r1_string_longa_com_repeticao_no_meio_retorna_false():
    assert is_happy("abcdefgfhij") is False


# ---------- Caso da docstring: aabb => False ----------

def test_r1_docstring_aabb_retorna_false():
    assert is_happy("aabb") is False


# ---------- Entradas não textuais / caracteres especiais ----------

def test_r1_digitos_distintos_retorna_true():
    assert is_happy("123") is True


def test_r1_digitos_com_repeticao_retorna_false():
    assert is_happy("1221") is False


def test_r1_maiusculas_e_minusculas_sao_diferentes():
    # "aA" são caracteres distintos; a janela "aAa" falha só por s[i] == s[i+2]
    assert is_happy("aAb") is True
    assert is_happy("aAa") is False


def test_r1_espacos_contam_como_caracteres():
    assert is_happy("a b") is True
    assert is_happy("a  ") is False


# ---------- Entradas inválidas (tipo não-string) ----------

def test_r1_none_levanta_typeerror():
    with pytest.raises(TypeError):
        is_happy(None)


def test_r1_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        is_happy(123)


def test_r1_lista_de_caracteres_funciona_como_sequencia():
    # Comportamento atual: a função opera sobre qualquer sequência indexável
    assert is_happy(["a", "b", "c"]) is True
    assert is_happy(["a", "a", "c"]) is False
