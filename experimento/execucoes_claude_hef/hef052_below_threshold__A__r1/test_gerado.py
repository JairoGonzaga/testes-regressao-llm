import pytest

from alvo import below_threshold


# R1: Retorna True se todos os números da lista forem menores que o limite t.
# R1: Retorna False se pelo menos um número for maior ou igual ao limite t.


def test_r1_exemplo_docstring_verdadeiro():
    # Exemplo da docstring: todos abaixo de 100
    assert below_threshold([1, 2, 4, 10], 100) is True


def test_r1_exemplo_docstring_falso():
    # Exemplo da docstring: 20 não é menor que 5
    assert below_threshold([1, 20, 4, 10], 5) is False


def test_r1_todos_abaixo_do_limite_retorna_true():
    assert below_threshold([1, 2, 3], 4) is True


def test_r1_um_elemento_maior_que_limite_retorna_false():
    assert below_threshold([1, 2, 10, 3], 5) is False


def test_r1_elemento_igual_ao_limite_retorna_false():
    # Fronteira: "below" significa estritamente menor que t
    assert below_threshold([1, 5, 3], 5) is False


def test_r1_elemento_um_abaixo_do_limite_retorna_true():
    # Fronteira: valor imediatamente menor que t
    assert below_threshold([1, 4, 3], 5) is True


def test_r1_lista_vazia_retorna_true():
    # Não há nenhum número que esteja acima ou igual ao limite
    assert below_threshold([], 10) is True


def test_r1_lista_com_um_elemento_abaixo_retorna_true():
    assert below_threshold([0], 1) is True


def test_r1_lista_com_um_elemento_igual_retorna_false():
    assert below_threshold([7], 7) is False


def test_r1_elementos_negativos_abaixo_do_limite_retorna_true():
    assert below_threshold([-5, -10, -1], 0) is True


def test_r1_limite_negativo_com_elemento_maior_retorna_false():
    assert below_threshold([-3, -1], -2) is False


def test_r1_limite_zero_com_elementos_positivos_retorna_false():
    assert below_threshold([1, 2], 0) is False


def test_r1_primeiro_elemento_viola_limite_retorna_false():
    assert below_threshold([10, 1, 2], 5) is False


def test_r1_ultimo_elemento_viola_limite_retorna_false():
    assert below_threshold([1, 2, 10], 5) is False
