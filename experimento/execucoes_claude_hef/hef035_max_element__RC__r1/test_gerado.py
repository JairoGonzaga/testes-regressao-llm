import pytest

from alvo import max_element


# R1 — Retorna o maior elemento da lista.


def test_r1_exemplo_docstring_simples():
    # Exemplo da docstring: [1, 2, 3] -> 3
    assert max_element([1, 2, 3]) == 3


def test_r1_exemplo_docstring_com_negativos():
    # Exemplo da docstring com negativos, repetidos e máximo no meio
    assert max_element([5, 3, -5, 2, -3, 3, 9, 0, 123, 1, -10]) == 123


def test_r1_elemento_unico():
    # Um único elemento: o laço nunca atualiza m, retorna o próprio l[0]
    assert max_element([7]) == 7


def test_r1_elemento_unico_negativo():
    assert max_element([-4]) == -4


def test_r1_elemento_unico_zero():
    assert max_element([0]) == 0


# Caminho: primeiro elemento é o máximo (if e > m nunca verdadeiro)


def test_r1_primeiro_elemento_e_o_maximo():
    assert max_element([10, 1, 2, 3, 4]) == 10


def test_r1_primeiro_elemento_e_o_maximo_com_negativos():
    assert max_element([-1, -2, -3]) == -1


# Caminho: último elemento é o máximo (atualização ocorre no fim do laço)


def test_r1_ultimo_elemento_e_o_maximo():
    assert max_element([1, 2, 3, 4, 10]) == 10


def test_r1_ultimo_elemento_maximo_com_negativos_antes():
    assert max_element([-5, -3, -10, -1]) == -1


# Caminho: máximo no meio da lista


def test_r1_maximo_no_meio():
    assert max_element([1, 9, 3]) == 9


# Valores-limite da comparação e > m


def test_r1_valor_igual_ao_maximo_nao_substitui():
    # Empates: e > m é falso, o resultado é o valor (igual em valor) já armazenado
    assert max_element([3, 3, 3]) == 3


def test_r1_duplicata_do_maximo_em_posicoes_distintas():
    assert max_element([3, 1, 3, 2]) == 3


def test_r1_diferenca_minima_acima_do_atual():
    # e = m + 1 deve substituir
    assert max_element([5, 6]) == 6


def test_r1_diferenca_minima_abaixo_do_atual():
    # e = m - 1 não deve substituir
    assert max_element([6, 5]) == 6


def test_r1_ordem_crescente():
    assert max_element([1, 2, 3, 4, 5]) == 5


def test_r1_ordem_decrescente():
    assert max_element([5, 4, 3, 2, 1]) == 5


# Valores de borda numéricos


def test_r1_todos_negativos():
    assert max_element([-5, -3, -10, -2, -7]) == -2


def test_r1_zero_como_maximo_entre_negativos():
    assert max_element([-5, 0, -3]) == 0


def test_r1_negativo_como_maximo_entre_zeros_e_negativos():
    assert max_element([0, -1, -2]) == 0


def test_r1_valores_grandes():
    assert max_element([10**12, 10**9, 10**15, -10**18]) == 10**15


def test_r1_floats():
    assert max_element([1.5, 2.25, -0.5, 2.0]) == 2.25


def test_r1_floats_e_inteiros_misturados():
    assert max_element([1, 2.5, 2]) == 2.5


def test_r1_strings_comparaveis():
    # O código usa apenas >, então funciona para tipos comparáveis
    assert max_element(["a", "c", "b"]) == "c"


def test_r1_nao_modifica_a_lista_original():
    entrada = [4, 9, 2]
    max_element(entrada)
    assert entrada == [4, 9, 2]


# Entradas inválidas (comportamento atual)


def test_r1_lista_vazia_levanta_indexerror():
    # l[0] é acessado antes do laço, então lista vazia gera IndexError
    with pytest.raises(IndexError):
        max_element([])


def test_r1_tipos_incomparaveis_levantam_typeerror():
    with pytest.raises(TypeError):
        max_element([1, "a", 2])


def test_r1_none_na_lista_levanta_typeerror():
    with pytest.raises(TypeError):
        max_element([1, None, 2])
