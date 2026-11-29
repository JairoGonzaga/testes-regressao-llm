import pytest
from alvo import check_if_last_char_is_a_letter


# ---------------------------------------------------------------------------
# R1 — Retorna True somente se o último caractere (após o último espaço) for
#      uma letra alfabética isolada (palavra de um único caractere).
#      Retorna False caso contrário.
# ---------------------------------------------------------------------------

# Exemplos oficiais da docstring
def test_r1_exemplo_apple_pie_retorna_false():
    assert check_if_last_char_is_a_letter("apple pie") is False


def test_r1_exemplo_apple_pi_e_retorna_true():
    assert check_if_last_char_is_a_letter("apple pi e") is True


def test_r1_exemplo_apple_pi_e_com_espaco_final_retorna_false():
    assert check_if_last_char_is_a_letter("apple pi e ") is False


def test_r1_exemplo_string_vazia_retorna_false():
    assert check_if_last_char_is_a_letter("") is False


# Caminho: letra isolada única (len == 1 e letra) -> True
def test_r1_letra_minuscula_isolada_sem_espaco_retorna_true():
    assert check_if_last_char_is_a_letter("a") is True


def test_r1_letra_maiuscula_isolada_sem_espaco_retorna_true():
    assert check_if_last_char_is_a_letter("Z") is True


def test_r1_letra_isolada_apos_espaco_retorna_true():
    assert check_if_last_char_is_a_letter("abc d") is True


def test_r1_letra_maiuscula_isolada_apos_espaco_retorna_true():
    assert check_if_last_char_is_a_letter("abc D") is True


# Valores-limite do intervalo ord(c.lower()) entre 97 ('a') e 122 ('z')
def test_r1_limite_inferior_a_minusculo_retorna_true():
    assert check_if_last_char_is_a_letter("x a") is True


def test_r1_limite_superior_z_minusculo_retorna_true():
    assert check_if_last_char_is_a_letter("x z") is True


def test_r1_limite_inferior_A_maiusculo_retorna_true():
    assert check_if_last_char_is_a_letter("x A") is True


def test_r1_limite_superior_Z_maiusculo_retorna_true():
    assert check_if_last_char_is_a_letter("x Z") is True


# Fora do intervalo 97..122 (após .lower()) -> False
def test_r1_caractere_logo_abaixo_do_a_96_retorna_false():
    # '`' tem ord 96, não é letra
    assert check_if_last_char_is_a_letter("x `") is False


def test_r1_caractere_logo_acima_do_z_123_retorna_false():
    # '{' tem ord 123, não é letra
    assert check_if_last_char_is_a_letter("x {") is False


def test_r1_caractere_logo_abaixo_do_A_64_retorna_false():
    # '@' tem ord 64
    assert check_if_last_char_is_a_letter("x @") is False


def test_r1_caractere_logo_acima_do_Z_91_retorna_false():
    # '[' tem ord 91 — após .lower() continua 91, fora do intervalo
    assert check_if_last_char_is_a_letter("x [") is False


# Dígitos e símbolos isolados -> False
def test_r1_digito_isolado_retorna_false():
    assert check_if_last_char_is_a_letter("abc 1") is False


def test_r1_digito_zero_isolado_retorna_false():
    assert check_if_last_char_is_a_letter("0") is False


def test_r1_simbolo_isolado_retorna_false():
    assert check_if_last_char_is_a_letter("abc !") is False


def test_r1_espaco_isolado_retorna_false():
    # split(' ') em " " gera ['', ''] -> último é '' (len 0)
    assert check_if_last_char_is_a_letter(" ") is False


# Caminho: último token com len > 1 -> False (parte de uma palavra)
def test_r1_letra_colada_na_palavra_retorna_false():
    assert check_if_last_char_is_a_letter("apple pie") is False


def test_r1_palavra_de_uma_letra_sem_separador_com_outra_palavra_retorna_false():
    assert check_if_last_char_is_a_letter("ab") is False


def test_r1_palavra_longa_retorna_false():
    assert check_if_last_char_is_a_letter("hello world") is False


# Caminho: último token vazio (espaço final) -> False
def test_r1_um_espaco_final_retorna_false():
    assert check_if_last_char_is_a_letter("a ") is False


def test_r1_multiplos_espacos_finais_retornam_false():
    assert check_if_last_char_is_a_letter("a   ") is False


# Entradas com múltiplos espaços intermediários
def test_r1_multiplos_espacos_antes_da_letra_retorna_true():
    # split(' ') -> ['a', '', '', 'b'] -> último = 'b'
    assert check_if_last_char_is_a_letter("a  ,  b") is True


def test_r1_letra_isolada_com_espacos_multiplos_no_meio_retorna_true():
    assert check_if_last_char_is_a_letter("apple   pi   e") is True


# Caracteres não ASCII fora do intervalo -> False
def test_r1_letra_acentuada_isolada_retorna_false():
    # 'é' tem ord 233, fora de 97..122
    assert check_if_last_char_is_a_letter("abc é") is False


def test_r1_caractere_unicode_isolado_retorna_false():
    assert check_if_last_char_is_a_letter("abc ✓") is False


# Tabulação e quebra de linha não são separadores para split(' ')
def test_r1_tab_nao_e_separador_retorna_false():
    # "a\tb" não tem espaço: token único de len 3
    assert check_if_last_char_is_a_letter("a\tb") is False


def test_r1_quebra_de_linha_no_final_retorna_false():
    # "a\n" -> split(' ') -> ['a\n'] len 2
    assert check_if_last_char_is_a_letter("a\n") is False


# Tipo de retorno: sempre booleano
@pytest.mark.parametrize("entrada", [
    "apple pie",
    "apple pi e",
    "apple pi e ",
    "",
    "a",
    "1",
])
def test_r1_retorno_e_sempre_bool(entrada):
    assert isinstance(check_if_last_char_is_a_letter(entrada), bool)
