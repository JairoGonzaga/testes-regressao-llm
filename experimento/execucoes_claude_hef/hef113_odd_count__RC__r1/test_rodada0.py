import pytest
from alvo import odd_count


# R1 — Para cada string de dígitos, conta os dígitos ímpares e monta a frase
# substituindo todas as ocorrências de "n"/"str"/"ng"/"nput" pelo contador.


def test_r1_exemplo_da_docstring_string_unica():
    # Exemplo literal da docstring: '1234567' tem 4 dígitos ímpares (1,3,5,7).
    assert odd_count(['1234567']) == [
        "the number of odd elements 4n the str4ng 4 of the 4nput."
    ]


def test_r1_exemplo_da_docstring_multiplas_strings():
    assert odd_count(['3', "11111111"]) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 8n the str8ng 8 of the 8nput.",
    ]


def test_r1_formato_exato_da_frase_com_contador_um():
    # Garante a template completa com contador 1, incluindo pontuação final.
    assert odd_count(['1']) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput."
    ]


def test_r1_ordem_de_saida_segue_ordem_de_entrada():
    # Cada elemento de saída corresponde ao elemento de entrada na mesma posição.
    resultado = odd_count(['2', '13', '246'])
    assert resultado == [
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 2n the str2ng 2 of the 2nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
    ]


# Caminho: lista vazia (laço não executa, retorna lista vazia).

def test_r1_lista_vazia_retorna_lista_vazia():
    assert odd_count([]) == []


# Caminho: string vazia (laço interno não executa, n = 0).

def test_r1_string_vazia_conta_zero():
    assert odd_count(['']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_r1_string_vazia_junto_com_outras():
    assert odd_count(['', '5']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
    ]


# Valores-limite do predicado `int(d) % 2 == 1`: 0 e 1 são bordas de paridade.

def test_r1_limite_digito_zero_nao_e_impar():
    assert odd_count(['0']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_r1_limite_digito_um_e_impar():
    assert odd_count(['1']) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput."
    ]


def test_r1_limite_digito_nove_e_impar():
    assert odd_count(['9']) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput."
    ]


def test_r1_todos_digitos_pares_conta_zero():
    assert odd_count(['02468']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_r1_todos_digitos_impares_conta_total():
    assert odd_count(['13579']) == [
        "the number of odd elements 5n the str5ng 5 of the 5nput."
    ]


def test_r1_mistura_pares_e_impares_conta_apenas_impares():
    # 0,2,4 pares; 1,3 ímpares -> 2
    assert odd_count(['01234']) == [
        "the number of odd elements 2n the str2ng 2 of the 2nput."
    ]


# Contador com dois dígitos: a frase repete o número inteiro em todas as posições.

def test_r1_contador_maior_que_nove_repete_numero_completo():
    s = '1' * 12
    assert odd_count([s]) == [
        "the number of odd elements 12n the str12ng 12 of the 12nput."
    ]


def test_r1_contador_dez_limite_inferior_de_dois_digitos():
    s = '1' * 10
    assert odd_count([s]) == [
        "the number of odd elements 10n the str10ng 10 of the 10nput."
    ]


def test_r1_contador_nove_limite_superior_de_um_digito():
    s = '1' * 9
    assert odd_count([s]) == [
        "the number of odd elements 9n the str9ng 9 of the 9nput."
    ]


# Entradas inválidas: o código não valida; caracteres não numéricos levantam ValueError
# ao chamar int(d), e a função propaga a exceção.

def test_r1_entrada_com_letra_levanta_value_error():
    with pytest.raises(ValueError):
        odd_count(['12a4'])


def test_r1_entrada_com_espaco_levanta_value_error():
    with pytest.raises(ValueError):
        odd_count(['1 3'])


def test_r1_entrada_com_sinal_negativo_levanta_value_error():
    # int('-') falha; o caractere '-' isolado não é dígito.
    with pytest.raises(ValueError):
        odd_count(['-1'])


def test_r1_entrada_nao_lista_de_strings_levanta_erro():
    # Iterar sobre um inteiro gera TypeError.
    with pytest.raises(TypeError):
        odd_count(12345)


def test_r1_none_na_lista_levanta_type_error():
    # Iterar sobre None gera TypeError.
    with pytest.raises(TypeError):
        odd_count([None])


def test_r1_none_como_entrada_levanta_type_error():
    with pytest.raises(TypeError):
        odd_count(None)
