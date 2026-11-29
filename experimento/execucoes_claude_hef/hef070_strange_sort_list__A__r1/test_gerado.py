import pytest
from alvo import strange_sort_list


# R1 — Ordenação "estranha": alterna mínimo e máximo dos restantes,
# começando pelo mínimo.

def test_r1_exemplo_docstring_quatro_elementos():
    # Regra R1: exemplo explícito da docstring
    assert strange_sort_list([1, 2, 3, 4]) == [1, 4, 2, 3]


def test_r1_todos_valores_iguais():
    # Regra R1: exemplo explícito da docstring
    assert strange_sort_list([5, 5, 5, 5]) == [5, 5, 5, 5]


def test_r1_lista_vazia():
    # Regra R1: exemplo explícito da docstring
    assert strange_sort_list([]) == []


def test_r1_comeca_pelo_minimo_e_alterna_max_min():
    # Regra R1: começa pelo mínimo, depois máximo dos restantes, depois mínimo...
    assert strange_sort_list([3, 1, 4, 2]) == [1, 4, 2, 3]


def test_r1_lista_desordenada_com_cinco_elementos():
    # Regra R1: alternância mínimo/máximo sobre elementos restantes
    assert strange_sort_list([9, 1, 8, 2, 7]) == [1, 9, 2, 8, 7]


def test_r1_lista_de_um_elemento():
    # Regra R1: fronteira — um único elemento permanece igual
    assert strange_sort_list([42]) == [42]


def test_r1_lista_de_dois_elementos():
    # Regra R1: fronteira — mínimo primeiro, depois o máximo restante
    assert strange_sort_list([2, 1]) == [1, 2]


def test_r1_valores_negativos():
    # Regra R1: os critérios de mínimo/máximo valem para inteiros negativos
    assert strange_sort_list([-3, -1, -2, 0]) == [-3, 0, -2, -1]


def test_r1_valores_repetidos_misturados():
    # Regra R1: repetições são tratadas como elementos restantes
    assert strange_sort_list([2, 2, 1, 1]) == [1, 2, 1, 2]


def test_r1_nao_altera_multiplicidade():
    # Regra R1: a saída é uma reordenação da entrada (mesmos elementos)
    entrada = [4, 1, 3, 1, 5]
    saida = strange_sort_list(entrada)
    assert sorted(saida) == sorted(entrada)
    assert len(saida) == len(entrada)
