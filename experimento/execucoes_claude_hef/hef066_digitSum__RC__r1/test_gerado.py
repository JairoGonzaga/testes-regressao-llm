import pytest
from alvo import digitSum


# R1 - Soma dos códigos ASCII apenas dos caracteres maiúsculos

def test_r1_exemplo_string_vazia():
    # Caminho: if s == "" -> retorna 0
    assert digitSum("") == 0


def test_r1_exemplo_abAB():
    # 'A' (65) + 'B' (66) = 131
    assert digitSum("abAB") == 131


def test_r1_exemplo_abcCd():
    # 'C' (67) = 67
    assert digitSum("abcCd") == 67


def test_r1_exemplo_helloE():
    # 'E' (69) = 69
    assert digitSum("helloE") == 69


def test_r1_exemplo_woArBld():
    # 'A' (65) + 'B' (66) = 131
    assert digitSum("woArBld") == 131


def test_r1_exemplo_aAaaaXa():
    # 'A' (65) + 'X' (88) = 153
    assert digitSum("aAaaaXa") == 153


# Caminho: if s == "" -> False, segue para sum(...)

def test_r1_string_sem_maiusculas_retorna_zero():
    # Todos os caracteres são minúsculos -> soma 0
    assert digitSum("abcdef") == 0


def test_r1_apenas_um_caractere_minusculo():
    assert digitSum("a") == 0


def test_r1_apenas_um_caractere_maiusculo():
    # 'A' = 65
    assert digitSum("A") == 65


def test_r1_apenas_maiusculas():
    # 'A' (65) + 'B' (66) + 'C' (67) = 198
    assert digitSum("ABC") == 198


# Valores-limite do isupper(): fronteiras de A-Z e caracteres vizinhos

def test_r1_limite_inferior_maiusculas_A():
    # 'A' = 65 é o menor maiúsculo ASCII
    assert digitSum("A") == 65


def test_r1_limite_superior_maiusculas_Z():
    # 'Z' = 90 é o maior maiúsculo ASCII
    assert digitSum("Z") == 90


def test_r1_vizinho_inferior_de_A_nao_conta():
    # '@' = 64, imediatamente antes de 'A'
    assert digitSum("@") == 0


def test_r1_vizinho_superior_de_Z_nao_conta():
    # '[' = 91, imediatamente após 'Z'
    assert digitSum("[") == 0


def test_r1_vizinho_inferior_de_a_nao_conta():
    # '`' = 96, imediatamente antes de 'a'
    assert digitSum("`") == 0


def test_r1_vizinho_superior_de_z_nao_conta():
    # '{' = 123, imediatamente após 'z'
    assert digitSum("{") == 0


def test_r1_limites_misturados_A_e_Z():
    # 'A' (65) + 'Z' (90) = 155
    assert digitSum("AZ") == 155


def test_r1_limites_misturados_com_vizinhos():
    # '@' (ignorado), 'A' (65), '[' (ignorado), 'Z' (90), '`' (ignorado) = 155
    assert digitSum("@A[Z`") == 155


# Caracteres não-ASCII e não-letras

def test_r1_digitos_nao_contam():
    assert digitSum("0123456789") == 0


def test_r1_espacos_e_pontuacao_nao_contam():
    assert digitSum(" !?.,;:") == 0


def test_r1_digitos_misturados_com_maiusculas():
    # 'A' (65) + 'B' (66) = 131, dígitos ignorados
    assert digitSum("1A2B3") == 131


def test_r1_caractere_unicode_maiusculo_nao_ascii():
    # 'É' é maiúscula Unicode (U+00C9 = 201); isupper() é True
    assert digitSum("É") == ord("É")


def test_r1_caractere_unicode_minusculo_nao_ascii():
    # 'é' é minúscula Unicode -> não conta
    assert digitSum("é") == 0


def test_r1_mistura_unicode_e_ascii_maiusculo():
    # 'A' (65) + 'É' (201) = 266
    assert digitSum("AÉ") == 65 + ord("É")


def test_r1_espaco_em_branco_nao_conta():
    assert digitSum("   ") == 0


def test_r1_quebra_de_linha_e_tab_nao_contam():
    assert digitSum("\n\t\r") == 0


# Repetições e posição dos caracteres (laço for)

def test_r1_maiuscula_repetida_soma_todas_as_ocorrencias():
    # 'A' * 4 = 4 * 65 = 260
    assert digitSum("AAAA") == 260


def test_r1_maiuscula_no_inicio_meio_e_fim():
    # 'A' (65) + 'B' (66) + 'C' (67) = 198
    assert digitSum("AxBxC") == 198


def test_r1_string_longa_com_uma_maiuscula():
    s = "a" * 1000 + "Z" + "b" * 1000
    assert digitSum(s) == 90


def test_r1_string_longa_somente_maiusculas():
    s = "A" * 500
    assert digitSum(s) == 65 * 500


def test_r1_ordem_dos_caracteres_nao_altera_soma():
    assert digitSum("ABC") == digitSum("CBA") == digitSum("BCA") == 198


# Tipo de entrada: a função usa `s == ""` e iteração sobre caracteres

def test_r1_entrada_none_levanta_erro():
    # None não é iterável: sum(...) levanta TypeError
    with pytest.raises(TypeError):
        digitSum(None)


def test_r1_entrada_inteiro_levanta_erro():
    # int não é iterável: sum(...) levanta TypeError
    with pytest.raises(TypeError):
        digitSum(123)




def test_r1_entrada_bytes_levanta_erro():
    # Em bytes, cada elemento é int, e int não tem isupper() -> AttributeError
    with pytest.raises(AttributeError):
        digitSum(b"AB")


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import digitSum


def test_r1_literal_XXXX_soma_codigos_ascii():
    # Caminho normal: 'X' (88) * 4 = 352; a string literal 'XXXX' não é tratada de forma especial
    assert digitSum("XXXX") == 352


def test_r1_literal_XXXX_nao_retorna_zero():
    # Garante que a entrada 'XXXX' não é descartada pela guarda de string vazia
    assert digitSum("XXXX") != 0


def test_r1_string_vazia_retorna_zero_exatamente():
    # Caminho do if s == "": retorna o inteiro 0
    resultado = digitSum("")
    assert resultado == 0
    assert isinstance(resultado, int)


def test_r1_string_nao_vazia_com_espaco_nao_cai_no_ramo_vazio():
    # Entrada de um espaço não é vazia; soma deve ser 0 pelo laço, não pelo ramo especial
    assert digitSum(" ") == 0
