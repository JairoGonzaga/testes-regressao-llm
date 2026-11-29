import pytest
from alvo import odd_count


# R1 — Para cada string de dígitos, conta os dígitos ímpares e gera a frase
# "the number of odd elements {n}n the str{n}ng {n} of the {n}nput."


def test_r1_exemplo_docstring_uma_string():
    # Exemplo da docstring: '1234567' tem 4 ímpares (1,3,5,7)
    assert odd_count(['1234567']) == [
        "the number of odd elements 4n the str4ng 4 of the 4nput."
    ]


def test_r1_exemplo_docstring_duas_strings():
    # Exemplo da docstring: '3' tem 1 ímpar; '11111111' tem 8 ímpares
    assert odd_count(['3', "11111111"]) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 8n the str8ng 8 of the 8nput.",
    ]


def test_r1_lista_vazia_retorna_lista_vazia():
    # Caminho do laço: nenhuma iteração, retorno da lista vazia
    assert odd_count([]) == []


def test_r1_string_vazia_conta_zero():
    # Limite inferior: string sem dígitos -> 0 ímpares
    assert odd_count(['']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_r1_apenas_pares_conta_zero():
    # Todos os dígitos pares -> 0 ímpares
    assert odd_count(['02468']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_r1_apenas_impares_conta_tamanho_da_string():
    # Todos os dígitos ímpares -> contagem igual ao comprimento
    assert odd_count(['13579']) == [
        "the number of odd elements 5n the str5ng 5 of the 5nput."
    ]


def test_r1_limite_digito_zero_e_par():
    # Limite do módulo: '0' é par, não deve ser contado
    assert odd_count(['0']) == [
        "the number of odd elements 0n the str0ng 0 of the 0nput."
    ]


def test_r1_limite_digito_nove_e_impar():
    # Limite superior do dígito: '9' é ímpar
    assert odd_count(['9']) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput."
    ]


def test_r1_limite_digito_um_e_impar():
    # Limite inferior dos ímpares: '1' é ímpar
    assert odd_count(['1']) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput."
    ]


def test_r1_mistura_pares_e_impares():
    # '2468' pares e '13' ímpares -> 2 ímpares
    assert odd_count(['246813']) == [
        "the number of odd elements 3n the str3ng 3 of the 3nput."
    ]


def test_r1_preserva_ordem_das_entradas():
    # Cada saída corresponde à entrada de mesma posição
    entrada = ['1', '', '22', '135']
    assert odd_count(entrada) == [
        "the number of odd elements 1n the str1ng 1 of the 1nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 0n the str0ng 0 of the 0nput.",
        "the number of odd elements 3n the str3ng 3 of the 3nput.",
    ]


def test_r1_retorna_lista_do_mesmo_tamanho_da_entrada():
    entrada = ['1', '2', '3', '4']
    assert len(odd_count(entrada)) == len(entrada)


def test_r1_retorno_e_do_tipo_lista():
    assert isinstance(odd_count(['12']), list)


def test_r1_contagem_com_dois_digitos_usa_str_do_inteiro():
    # n >= 10 deve aparecer como "10" em todas as posições da frase
    assert odd_count(['1' * 10]) == [
        "the number of odd elements 10n the str10ng 10 of the 10nput."
    ]


def test_r1_entrada_invalida_nao_digito_levanta_valueerror():
    # Caracter não numérico: int(d) lança ValueError
    with pytest.raises(ValueError):
        odd_count(['12a4'])


def test_r1_entrada_invalida_nao_lista_levanta_erro():
    # Entrada None não é iterável
    with pytest.raises(TypeError):
        odd_count(None)
