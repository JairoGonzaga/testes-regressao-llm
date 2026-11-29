import pytest

from alvo import make_a_pile


# R1 — Primeiro nível tem n pedras; cada nível seguinte é o próximo ímpar
# (se n for ímpar) ou o próximo par (se n for par). A lista tem n elementos.


def test_r1_exemplo_da_docstring_n3():
    # Exemplo explícito da especificação: n ímpar -> próximos ímpares.
    assert make_a_pile(3) == [3, 5, 7]


def test_r1_n_impar_sequencia_de_impares():
    # n ímpar: primeiro nível é n, depois cada nível soma 2 (próximo ímpar).
    assert make_a_pile(5) == [5, 7, 9, 11, 13]


def test_r1_n_par_sequencia_de_pares():
    # n par: primeiro nível é n, depois cada nível soma 2 (próximo par).
    assert make_a_pile(4) == [4, 6, 8, 10]


def test_r1_tamanho_da_lista_igual_a_n():
    # A pilha tem exatamente n níveis.
    for n in (1, 2, 3, 4, 5, 10):
        assert len(make_a_pile(n)) == n


def test_r1_primeiro_nivel_tem_n_pedras():
    # O primeiro nível (índice 0) tem exatamente n pedras.
    for n in (1, 2, 3, 4, 7, 8):
        assert make_a_pile(n)[0] == n


def test_r1_valor_limite_n1():
    # Fronteira inferior: n = 1 (inteiro positivo mínimo) gera [1].
    assert make_a_pile(1) == [1]


def test_r1_valor_limite_n2():
    # Fronteira: n = 2 (menor número par positivo).
    assert make_a_pile(2) == [2, 4]


def test_r1_cada_nivel_e_o_proximo_de_mesma_paridade():
    # Para qualquer n, cada nível seguinte difere do anterior em 2
    # (o próximo ímpar ou o próximo par, conforme a paridade de n).
    for n in range(1, 15):
        pilha = make_a_pile(n)
        for anterior, atual in zip(pilha, pilha[1:]):
            assert atual - anterior == 2


def test_r1_todos_niveis_mesma_paridade_de_n():
    # Todos os níveis têm a mesma paridade de n (ímpares se n é ímpar,
    # pares se n é par).
    for n in range(1, 15):
        pilha = make_a_pile(n)
        assert all(x % 2 == n % 2 for x in pilha)


def test_r1_retorna_lista():
    # O retorno é uma lista de inteiros.
    resultado = make_a_pile(6)
    assert isinstance(resultado, list)
    assert all(isinstance(x, int) for x in resultado)
