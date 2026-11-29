import pytest
from alvo import check_if_last_char_is_a_letter


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_apple_pie_retorna_false():
    assert check_if_last_char_is_a_letter("apple pie") is False


def test_r1_exemplo_apple_pi_e_retorna_true():
    assert check_if_last_char_is_a_letter("apple pi e") is True


def test_r1_exemplo_apple_pi_e_com_espaco_final_retorna_false():
    assert check_if_last_char_is_a_letter("apple pi e ") is False


def test_r1_string_vazia_retorna_false():
    assert check_if_last_char_is_a_letter("") is False


# ---------------------------------------------------------------------------
# R1 - Caminho: última "palavra" com 1 caractere (len(check) == 1)
# ---------------------------------------------------------------------------

def test_r1_unico_caractere_letra_minuscula_retorna_true():
    assert check_if_last_char_is_a_letter("a") is True


def test_r1_unico_caractere_letra_maiuscula_retorna_true():
    assert check_if_last_char_is_a_letter("Z") is True


def test_r1_palavra_de_uma_letra_precedida_de_espaco_retorna_true():
    assert check_if_last_char_is_a_letter("x y") is True


# ---------------------------------------------------------------------------
# R1 - Caminho: len(check) != 1 (palavra com mais de um caractere)
# ---------------------------------------------------------------------------

def test_r1_ultima_palavra_com_dois_caracteres_retorna_false():
    assert check_if_last_char_is_a_letter("ab") is False


def test_r1_ultima_palavra_longa_terminando_em_letra_retorna_false():
    assert check_if_last_char_is_a_letter("apple") is False


def test_r1_palavra_longa_seguida_de_letra_isolada_retorna_true():
    assert check_if_last_char_is_a_letter("hello world a") is True


# ---------------------------------------------------------------------------
# R1 - Caminho: len(check) == 0 (espaço(s) no fim)
# ---------------------------------------------------------------------------

def test_r1_apenas_espaco_retorna_false():
    assert check_if_last_char_is_a_letter(" ") is False


def test_r1_multiplos_espacos_no_fim_retorna_false():
    assert check_if_last_char_is_a_letter("a  ") is False


def test_r1_letra_isolada_seguida_de_espaco_retorna_false():
    assert check_if_last_char_is_a_letter("a ") is False


# ---------------------------------------------------------------------------
# R1 - Valores-limite de ord(check.lower()) em [97, 122] (a..z)
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_a_minusculo_retorna_true():
    # ord('a') == 97
    assert check_if_last_char_is_a_letter("a") is True


def test_r1_limite_superior_z_minusculo_retorna_true():
    # ord('z') == 122
    assert check_if_last_char_is_a_letter("z") is True


def test_r1_limite_superior_z_maiusculo_retorna_true():
    # 'Z'.lower() == 'z' (122)
    assert check_if_last_char_is_a_letter("Z") is True


def test_r1_limite_inferior_A_maiusculo_retorna_true():
    # 'A'.lower() == 'a' (97)
    assert check_if_last_char_is_a_letter("A") is True


def test_r1_caractere_logo_abaixo_de_a_retorna_false():
    # '`' tem ord 96
    assert check_if_last_char_is_a_letter("`") is False


def test_r1_caractere_logo_acima_de_z_retorna_false():
    # '{' tem ord 123
    assert check_if_last_char_is_a_letter("{") is False


def test_r1_caractere_logo_abaixo_de_A_maiusculo_retorna_false():
    # '@' tem ord 64, lower() não altera
    assert check_if_last_char_is_a_letter("@") is False


def test_r1_caractere_logo_acima_de_Z_maiusculo_retorna_false():
    # '[' tem ord 91, lower() não altera
    assert check_if_last_char_is_a_letter("[") is False


# ---------------------------------------------------------------------------
# R1 - Caracteres não alfabéticos como último caractere isolado
# ---------------------------------------------------------------------------

def test_r1_digito_isolado_retorna_false():
    assert check_if_last_char_is_a_letter("1") is False


def test_r1_digito_isolado_precedido_de_espaco_retorna_false():
    assert check_if_last_char_is_a_letter("abc 9") is False


def test_r1_pontuacao_isolada_retorna_false():
    assert check_if_last_char_is_a_letter("!") is False


def test_r1_pontuacao_isolada_precedida_de_espaco_retorna_false():
    assert check_if_last_char_is_a_letter("texto ?") is False


def test_r1_letra_acentuada_isolada_retorna_false():
    # 'é' tem ord 233, fora do intervalo 97..122
    assert check_if_last_char_is_a_letter("é") is False


# ---------------------------------------------------------------------------
# R1 - Separador não é espaço: apenas ' ' delimita palavras
# ---------------------------------------------------------------------------

def test_r1_tab_nao_separa_palavras_retorna_false():
    # split(' ') não quebra em '\t'; "a\tb" tem len 3
    assert check_if_last_char_is_a_letter("a\tb") is False


def test_r1_quebra_de_linha_nao_separa_palavras_retorna_false():
    assert check_if_last_char_is_a_letter("a\nb") is False


def test_r1_tab_antes_de_letra_isolada_com_espaco_retorna_true():
    # "a\t b" -> split(' ') gera ['a\t', 'b']; último = 'b'
    assert check_if_last_char_is_a_letter("a\t b") is True


# ---------------------------------------------------------------------------
# R1 - Entradas com caracteres Unicode fora do intervalo ASCII
# ---------------------------------------------------------------------------

def test_r1_letra_grega_isolada_retorna_false():
    # 'α' tem ord 945
    assert check_if_last_char_is_a_letter("α") is False


def test_r1_kelvin_sign_maiusculo_isolado_retorna_true():
    # 'K' (U+212A) -> lower() == 'k' (ord 107), dentro do intervalo
    assert check_if_last_char_is_a_letter("\u212a") is True


def test_r1_emoji_isolado_retorna_false():
    assert check_if_last_char_is_a_letter("😀") is False
