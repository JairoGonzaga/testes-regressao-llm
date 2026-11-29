import pytest
from alvo import digitSum


# R1 — Soma dos códigos ASCII apenas dos caracteres maiúsculos


def test_r1_string_vazia_retorna_zero():
    # Caminho: if s == "" -> return 0
    assert digitSum("") == 0


def test_r1_exemplo_abAB_retorna_131():
    assert digitSum("abAB") == 131


def test_r1_exemplo_abcCd_retorna_67():
    assert digitSum("abcCd") == 67


def test_r1_exemplo_helloE_retorna_69():
    assert digitSum("helloE") == 69


def test_r1_exemplo_woArBld_retorna_131():
    assert digitSum("woArBld") == 131


def test_r1_exemplo_aAaaaXa_retorna_153():
    assert digitSum("aAaaaXa") == 153


def test_r1_somente_minusculas_retorna_zero():
    # Caminho: laço executa, nenhum char.isupper() True -> soma 0
    assert digitSum("abcdefghijklmnopqrstuvwxyz") == 0


def test_r1_somente_maiusculas_soma_ascii_de_todas():
    # 'A'=65, 'B'=66, 'C'=67 -> 198
    assert digitSum("ABC") == 198


def test_r1_um_unico_maiusculo_retorna_seu_ascii():
    assert digitSum("A") == 65
    assert digitSum("Z") == 90


def test_r1_um_unico_minusculo_retorna_zero():
    assert digitSum("a") == 0
    assert digitSum("z") == 0


# Valores-limite dos caracteres ASCII maiúsculos (limite inferior/superior de 'A'..'Z')


def test_r1_limite_inferior_maiusculo_A_fronteira_com_@():
    # '@' (64) não é maiúscula; 'A' (65) é
    assert digitSum("@") == 0
    assert digitSum("A") == 65
    assert digitSum("@A") == 65


def test_r1_limite_superior_maiusculo_Z_fronteira_com_bracket():
    # 'Z' (90) é maiúscula; '[' (91) não é
    assert digitSum("Z") == 90
    assert digitSum("[") == 0
    assert digitSum("Z[") == 90


def test_r1_limites_de_minusculas_nao_contam():
    # '`' (96) e '{' (123) estão fora de 'a'..'z' e não são maiúsculas
    assert digitSum("`") == 0
    assert digitSum("{") == 0


# Caracteres não alfabéticos e não maiúsculos


def test_r1_digitos_nao_contam():
    assert digitSum("0123456789") == 0


def test_r1_espacos_e_pontuacao_nao_contam():
    assert digitSum(" !@#$%^&*()") == 0


def test_r1_mistura_com_digitos_e_espacos_soma_apenas_maiusculas():
    # 'A'=65, 'B'=66 -> 131
    assert digitSum("1 A 2 B 3") == 131


# Caracteres Unicode não ASCII


def test_r1_maiuscula_unicode_nao_ascii_e_somada_pelo_ord():
    # 'É' (U+00C9) é maiúscula; ord = 201
    assert digitSum("É") == 201


def test_r1_minuscula_unicode_nao_contam():
    # 'é' (U+00E9) não é maiúscula
    assert digitSum("é") == 0


def test_r1_mistura_unicode_e_ascii():
    # 'A'=65 + 'É'=201 = 266
    assert digitSum("aAéÉ") == 266


# Repetições e comprimento


def test_r1_maiusculas_repetidas_somam_cada_ocorrencia():
    assert digitSum("AAAA") == 65 * 4


def test_r1_string_longa_com_uma_maiuscula():
    assert digitSum("a" * 1000 + "Q" + "b" * 1000) == ord("Q")


# Entradas inválidas: o código não valida tipo; comportamento atual é levantar erro


def test_r1_none_levanta_type_error():
    # 'None == ""' é False; iterar None levanta TypeError
    with pytest.raises(TypeError):
        digitSum(None)


def test_r1_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        digitSum(123)


def test_r1_lista_de_strings_levanta_attribute_error():
    # Iterar lista gera elementos str; a lista não tem .isupper, mas
    # o laço itera sobre itens: 'a'.isupper() funciona para strings,
    # então ['A', 'b'] soma 65 (somente o item 'A' é maiúsculo).
    assert digitSum(["A", "b"]) == 65
