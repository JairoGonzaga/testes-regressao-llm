import pytest
from alvo import sort_third


# R1 — Índices não divisíveis por 3 permanecem idênticos; índices divisíveis por 3
# recebem os valores dessas posições de l, ordenados entre si.

def test_r1_exemplo_docstring_sem_alteracao_relevante():
    # Exemplo da docstring: índices 0, 3, 6 contêm [1, 3... ] -> índices 0 e 3 e 6
    # Entrada [1, 2, 3]: índice 0 é o único divisível por 3 -> valor 1 permanece.
    assert sort_third([1, 2, 3]) == [1, 2, 3]


def test_r1_exemplo_docstring_com_reordenacao():
    # Índices divisíveis por 3: 0, 3, 6 -> valores 5, 4, 2 -> ordenados: 2, 4, 5
    # Índices não divisíveis (1, 2, 4, 5) permanecem: 6, 3, 8, 9
    assert sort_third([5, 6, 3, 4, 8, 9, 2]) == [2, 6, 3, 4, 8, 9, 5]


def test_r1_lista_vazia():
    # Sem índices, nada a alterar: a saída deve ser uma lista vazia.
    assert sort_third([]) == []


def test_r1_lista_com_um_elemento():
    # Apenas o índice 0 (divisível por 3) existe; sem outro valor para ordenar.
    assert sort_third([7]) == [7]


def test_r1_lista_com_dois_elementos_nao_muda_fronteira():
    # Índice 0 é o único divisível por 3 entre 0 e 1; índice 1 não é divisível.
    assert sort_third([9, 4]) == [9, 4]


def test_r1_indices_nao_divisiveis_sao_preservados():
    # Índices 1, 2, 4, 5 (não divisíveis por 3) devem permanecer inalterados.
    entrada = [10, 20, 30, 40, 50, 60, 70]
    saida = sort_third(entrada)
    for i in (1, 2, 4, 5):
        assert saida[i] == entrada[i]


def test_r1_valores_divisiveis_por_3_sao_ordenados():
    # Índices 0, 3, 6 contêm 9, 1, 5 -> devem ficar ordenados: 1, 5, 9.
    entrada = [9, 0, 0, 1, 0, 0, 5]
    saida = sort_third(entrada)
    assert [saida[0], saida[3], saida[6]] == [1, 5, 9]


def test_r1_preserva_multiconjunto_de_valores_divisiveis_por_3():
    # Os valores nas posições divisíveis por 3 devem ser uma permutação dos originais.
    entrada = [8, 1, 2, 3, 4, 5, 6, 7, 0]
    saida = sort_third(entrada)
    assert sorted([entrada[0], entrada[3], entrada[6]]) == sorted([saida[0], saida[3], saida[6]])


def test_r1_valores_repetidos_nas_posicoes_divisiveis_por_3():
    # Índices 0, 3, 6 com valores repetidos: [4, 2, 4, 4, 1, 1, 3]
    # Posições 0, 3, 6 -> [4, 4, 3] -> ordenado: [3, 4, 4]
    entrada = [4, 2, 4, 4, 1, 1, 3]
    saida = sort_third(entrada)
    assert [saida[0], saida[3], saida[6]] == [3, 4, 4]
    assert saida[1:3] == [2, 4]
    assert saida[4:6] == [1, 1]


def test_r1_valores_negativos_e_zero():
    # Índices 0, 3 -> valores -1 e 0; ordenados: -1, 0.
    entrada = [0, 5, 6, -1, 7]
    saida = sort_third(entrada)
    assert [saida[0], saida[3]] == [-1, 0]
    assert saida[1:3] == [5, 6]
    assert saida[4] == 7


def test_r1_nao_modifica_lista_original():
    # A função retorna l' e não deve alterar a lista de entrada (inferido da especificação
    # de retorno de uma nova lista l' a partir de l).
    entrada = [5, 6, 3, 4, 8, 9, 2]
    copia = list(entrada)
    sort_third(entrada)
    assert entrada == copia


def test_r1_tamanho_da_saida_igual_ao_da_entrada():
    # l' deve ter o mesmo comprimento de l.
    entrada = [3, 1, 2, 9, 7, 4, 8, 6]
    assert len(sort_third(entrada)) == len(entrada)
