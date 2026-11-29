import pytest

from alvo import next_smallest


# R1 — Retorna o 2º menor elemento da lista; retorna None se não existir.

def test_r1_exemplo_lista_crescente():
    # Exemplo da docstring
    assert next_smallest([1, 2, 3, 4, 5]) == 2


def test_r1_exemplo_lista_desordenada():
    # Exemplo da docstring: o 2º menor é 2, independentemente da ordem
    assert next_smallest([5, 1, 4, 3, 2]) == 2


def test_r1_lista_vazia_retorna_none():
    # Exemplo da docstring: não há 2º elemento
    assert next_smallest([]) is None


def test_r1_elementos_iguais_retorna_none():
    # Exemplo da docstring: [1, 1] não tem um 2º menor elemento distinto
    assert next_smallest([1, 1]) is None


def test_r1_lista_com_um_elemento_retorna_none():
    # Fronteira: apenas um elemento não possui 2º menor
    assert next_smallest([7]) is None


def test_r1_dois_elementos_distintos_retorna_o_maior():
    # Fronteira: com dois valores distintos, o 2º menor é o maior dos dois
    assert next_smallest([3, 8]) == 8


def test_r1_dois_elementos_distintos_ordem_invertida():
    # Fronteira: mesma regra, ordem invertida
    assert next_smallest([8, 3]) == 8


def test_r1_valores_repetidos_considera_valor_distinto():
    # Elementos repetidos do menor valor não contam como 2º menor distinto
    assert next_smallest([1, 1, 2]) == 2


def test_r1_menor_valor_repetido_varias_vezes_retorna_none():
    # Apenas um valor distinto presente: não há 2º menor
    assert next_smallest([4, 4, 4, 4]) is None


def test_r1_numeros_negativos():
    # Inteiros negativos são válidos e seguem a mesma regra
    assert next_smallest([-5, -1, -3]) == -3


def test_r1_zero_e_negativos():
    # Mistura de zero e negativos
    assert next_smallest([0, -2, 5, -1]) == -1


def test_r1_lista_com_duplicatas_do_segundo_menor():
    # O 2º menor distinto é 2, mesmo com duplicatas
    assert next_smallest([1, 2, 2, 3, 3]) == 2
