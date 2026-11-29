import pytest
from alvo import digitSum


# R1 — Soma dos códigos ASCII apenas dos caracteres maiúsculos (A-Z)

def test_r1_entrada_vazia_retorna_zero():
    # Exemplo da docstring: digitSum("") => 0
    assert digitSum("") == 0


def test_r1_exemplo_abAB_retorna_131():
    # Exemplo da docstring: apenas 'A' (65) e 'B' (66) são maiúsculos
    assert digitSum("abAB") == 131


def test_r1_exemplo_abcCd_retorna_67():
    # Exemplo da docstring: apenas 'C' (67) é maiúsculo
    assert digitSum("abcCd") == 67


def test_r1_exemplo_helloE_retorna_69():
    # Exemplo da docstring: apenas 'E' (69) é maiúsculo
    assert digitSum("helloE") == 69


def test_r1_exemplo_woArBld_retorna_131():
    # Exemplo da docstring: 'A' (65) e 'B' (66)
    assert digitSum("woArBld") == 131


def test_r1_exemplo_aAaaaXa_retorna_153():
    # Exemplo da docstring: 'A' (65) e 'X' (88)
    assert digitSum("aAaaaXa") == 153


def test_r1_somente_minusculas_retorna_zero():
    # Nenhum caractere maiúsculo presente: soma deve ser 0
    assert digitSum("abcdefghijklmnopqrstuvwxyz") == 0


def test_r1_somente_maiusculas_soma_todos_os_codigos():
    # Todos os caracteres maiúsculos devem ser somados
    # A(65)+B(66)+C(67) = 198
    assert digitSum("ABC") == 198


def test_r1_limite_inferior_maiusculo_A_retorna_65():
    # Fronteira inferior do intervalo de maiúsculas: 'A' = 65
    assert digitSum("A") == 65


def test_r1_limite_superior_maiusculo_Z_retorna_90():
    # Fronteira superior do intervalo de maiúsculas: 'Z' = 90
    assert digitSum("Z") == 90


def test_r1_caracteres_adjacentes_fora_do_intervalo_nao_contam():
    # '@' (64) e '[' (91) estão imediatamente fora de A-Z e não devem ser somados
    assert digitSum("@[") == 0


def test_r1_minuscula_a_e_z_nao_contam():
    # 'a' (97) e 'z' (122) são minúsculas e não devem ser somadas
    assert digitSum("az") == 0


def test_r1_mistura_maiusculas_nas_fronteiras_e_minusculas():
    # 'A'(65) + 'Z'(90) = 155; minúsculas ignoradas
    assert digitSum("aAzZ") == 155


def test_r1_digitos_e_simbolos_nao_contam():
    # Dígitos e símbolos não são caracteres maiúsculos
    assert digitSum("0123456789!@#$%^&*()") == 0


def test_r1_espacos_nao_contam():
    # Espaços não são maiúsculas
    assert digitSum("A B C") == 198


def test_r1_resultado_e_inteiro():
    # A soma de códigos ASCII deve ser um inteiro
    assert isinstance(digitSum("AbC"), int)
