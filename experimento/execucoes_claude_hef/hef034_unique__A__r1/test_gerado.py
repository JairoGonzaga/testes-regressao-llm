import pytest
from alvo import unique


# R1 — Retorna os elementos únicos de uma lista, ordenados.

def test_r1_exemplo_da_docstring():
    # Verifica o exemplo fornecido na docstring.
    assert unique([5, 3, 5, 2, 3, 3, 9, 0, 123]) == [0, 2, 3, 5, 9, 123]


def test_r1_lista_vazia_retorna_lista_vazia():
    # Fronteira: lista vazia não possui elementos únicos.
    assert unique([]) == []


def test_r1_lista_com_um_elemento():
    # Fronteira: um único elemento é retornado como está.
    assert unique([7]) == [7]


def test_r1_todos_elementos_iguais_retornam_um_unico():
    # Fronteira: remove todas as repetições, mantendo apenas uma ocorrência.
    assert unique([4, 4, 4, 4]) == [4]


def test_r1_todos_elementos_distintos_apenas_ordenados():
    # Sem duplicatas, o resultado é a própria lista em ordem crescente.
    assert unique([3, 1, 2]) == [1, 2, 3]


def test_r1_ja_ordenada_sem_duplicatas_permanece_igual():
    assert unique([1, 2, 3, 4]) == [1, 2, 3, 4]


def test_r1_ordem_crescente_independe_da_ordem_de_entrada():
    # A saída deve estar ordenada, qualquer que seja a ordem de entrada.
    assert unique([9, 8, 7, 1, 2]) == [1, 2, 7, 8, 9]


def test_r1_numeros_negativos_sao_ordenados():
    assert unique([-1, 3, -1, 0, -5]) == [-5, -1, 0, 3]


def test_r1_zero_e_incluido_quando_presente():
    assert unique([0, 0, 1]) == [0, 1]


def test_r1_retorna_lista_nova_nao_altera_entrada():
    # A entrada não deve ser modificada pela função.
    entrada = [3, 1, 3]
    resultado = unique(entrada)
    assert resultado == [1, 3]
    assert entrada == [3, 1, 3]


def test_r1_resultado_e_do_tipo_lista():
    assert isinstance(unique([2, 1, 2]), list)


def test_r1_strings_sao_ordenadas_lexicograficamente():
    # Os elementos são ordenáveis; a ordenação segue a ordem natural do tipo.
    assert unique(["b", "a", "b", "c"]) == ["a", "b", "c"]
