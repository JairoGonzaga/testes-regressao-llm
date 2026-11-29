import pytest
from alvo import odd_count


# R1 — Exemplos da docstring

def test_r1_exemplo_unico_string_com_digitos_mistos():
    # '1234567' possui 4 dígitos ímpares (1, 3, 5, 7)
    assert odd_count(['1234567']) == [
        "the number of odd elements 4n the str4ng 4 of the 4nput."
    ]


def test_r1_exemplo_multiplas_strings():
    # '3' possui 1 ímpar; '11111111' possui 8 ímpares
    assert odd_count(['3', "11111111"]) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 8n the str8ng 8 of the 8nput.",
    ]


def test_r1_cada_elemento_de_saida_corresponde_a_string_de_entrada_na_mesma_posicao():
    # '24680' possui 0 ímpares; '13579' possui 5 ímpares
    assert odd_count(['24680', '13579']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 5n the str5ng 5 of the 5nput.",
    ]


# R1 — Fronteiras de contagem de ímpares

def test_r1_string_somente_com_digitos_pares_resulta_em_zero():
    assert odd_count(['02468']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_r1_string_somente_com_digitos_impares_conta_todos():
    assert odd_count(['13579']) == [
        "the number of odd elements 5n the str5ng 5 of the 5nput."
    ]


def test_r1_um_unico_digito_impar():
    assert odd_count(['7']) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput."
    ]


def test_r1_um_unico_digito_par():
    assert odd_count(['4']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_r1_zero_como_digito_par_nao_e_contado():
    assert odd_count(['0']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_r1_contagem_de_ímpares_em_string_com_muitos_digitos():
    # 1,3,5,7,9 -> 5 ímpares entre 10 dígitos
    assert odd_count(['1234567890']) == [
        "the number of odd elements 5n the str5ng 5 of the 5nput."
    ]


# R1 — Lista vazia (fronteira)

def test_r1_lista_vazia_retorna_lista_vazia():
    assert odd_count([]) == []


# R1 — Ordem e quantidade de elementos da saída

def test_r1_quantidade_de_elementos_de_saida_igual_a_de_entrada():
    entrada = ['1', '22', '333', '4444']
    assert len(odd_count(entrada)) == len(entrada)


def test_r1_preserva_ordem_das_strings_de_entrada():
    # '135' -> 3 ímpares; '246' -> 0 ímpares; '1' -> 1 ímpar
    resultado = odd_count(['135', '246', '1'])
    assert resultado == [
        "the number of odd elements 3n the str3ng 3 of the 3nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
    ]


# R1 — Substituição de todas as ocorrências de 'i' pela contagem

def test_r1_substitui_todas_as_ocorrencias_do_indicador_pela_contagem():
    resultado = odd_count(['1357'])[0]
    # Contagem de ímpares = 4; cada ocorrência do marcador deve ser 4
    assert resultado == "the number of odd elements 4n the str4ng 4 of the 4nput."
    assert "1n" not in resultado.replace("4n", "")
    assert "str1ng" not in resultado


# R1 — Strings de entrada com dígitos repetidos

def test_r1_digitos_repetidos_sao_contados_individualmente():
    # '1111' -> 4 ímpares
    assert odd_count(['1111']) == [
        "the number of odd elements 4n the str4ng 4 of the 4nput."
    ]


# R1 — Múltiplas strings com contagens distintas

def test_r1_contagens_independentes_para_cada_string():
    entrada = ['2', '13', '246', '135']
    assert odd_count(entrada) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 2n the str2ng 2 of the 2nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 3n the str3ng 3 of the 3nput.",
    ]


# R1 — Entradas fora do domínio (cada string deve conter apenas dígitos)

def test_r1_string_com_caractere_nao_numerico_nao_deve_ser_aceita():
    with pytest.raises(Exception):
        odd_count(['12a4'])


def test_r1_string_vazia_nao_deve_ser_aceita():
    with pytest.raises(Exception):
        odd_count([''])
