import pytest
from alvo import filter_integers


# R1 — Filtra a lista mantendo apenas inteiros (exemplos da docstring)

def test_r1_mixed_types_keeps_only_integers():
    # Exemplo da docstring: string e float são descartados
    assert filter_integers(['a', 3.14, 5]) == [5]


def test_r1_mixed_with_containers_keeps_only_integers():
    # Exemplo da docstring: strings, dict e list são descartados
    assert filter_integers([1, 2, 3, 'abc', {}, []]) == [1, 2, 3]


def test_r1_empty_list_returns_empty_list():
    # Fronteira: lista vazia não possui inteiros
    assert filter_integers([]) == []


def test_r1_no_integers_returns_empty_list():
    # Nenhum valor é inteiro
    assert filter_integers(['a', 3.14, 'b', None, [], {}]) == []


def test_r1_all_integers_are_kept():
    # Todos os valores são inteiros, nada deve ser removido
    assert filter_integers([1, 2, 3]) == [1, 2, 3]


def test_r1_preserves_order_of_integers():
    # A ordem relativa dos inteiros na entrada deve ser mantida
    assert filter_integers([3, 'x', 1, 2.5, 2]) == [3, 1, 2]


def test_r1_negative_and_zero_integers_are_kept():
    # Inteiros negativos e zero são inteiros válidos
    assert filter_integers([-1, 0, 7, -10]) == [-1, 0, 7, -10]


def test_r1_returns_list_type():
    # O retorno deve ser uma lista
    result = filter_integers([1, 'a'])
    assert isinstance(result, list)


def test_r1_returns_only_int_elements():
    # Todos os elementos retornados devem ser inteiros
    result = filter_integers([1, 'a', 2.0, 3, True])
    assert all(isinstance(v, int) for v in result)
