import pytest
from alvo import filter_by_prefix


# R1 — Filtra a lista mantendo apenas strings que começam com o prefixo.

def test_r1_empty_list_returns_empty_list():
    # Exemplo da docstring: lista vazia retorna lista vazia
    assert filter_by_prefix([], 'a') == []


def test_r1_docstring_example_filters_by_prefix():
    # Exemplo da docstring
    assert filter_by_prefix(['abc', 'bcd', 'cde', 'array'], 'a') == ['abc', 'array']


def test_r1_keeps_only_strings_starting_with_prefix():
    result = filter_by_prefix(['apple', 'banana', 'avocado', 'cherry'], 'a')
    assert result == ['apple', 'avocado']


def test_r1_no_matches_returns_empty_list():
    assert filter_by_prefix(['abc', 'bcd', 'cde'], 'z') == []


def test_r1_all_match_returns_all_elements():
    assert filter_by_prefix(['abc', 'abd', 'abe'], 'ab') == ['abc', 'abd', 'abe']


def test_r1_preserves_original_order():
    result = filter_by_prefix(['ab3', 'xa', 'ab1', 'ab2'], 'ab')
    assert result == ['ab3', 'ab1', 'ab2']


def test_r1_preserves_duplicates():
    result = filter_by_prefix(['abc', 'abc', 'xyz', 'abc'], 'ab')
    assert result == ['abc', 'abc', 'abc']


def test_r1_is_case_sensitive():
    # startswith é sensível a maiúsculas/minúsculas
    assert filter_by_prefix(['Apple', 'apple', 'APPLE'], 'a') == ['apple']
    assert filter_by_prefix(['Apple', 'apple', 'APPLE'], 'A') == ['Apple', 'APPLE']


def test_r1_empty_prefix_matches_every_string():
    # Prefixo vazio: str.startswith('') é sempre True
    assert filter_by_prefix(['abc', '', 'xyz'], '') == ['abc', '', 'xyz']


def test_r1_empty_prefix_with_empty_list():
    assert filter_by_prefix([], '') == []


def test_r1_empty_string_element_only_matches_empty_prefix():
    assert filter_by_prefix(['', 'a'], 'a') == ['a']
    assert filter_by_prefix(['', 'a'], '') == ['', 'a']


def test_r1_prefix_longer_than_string_does_not_match():
    assert filter_by_prefix(['ab', 'a'], 'abc') == []


def test_r1_prefix_equal_to_string_matches():
    # Limite: string igual ao prefixo deve ser incluída
    assert filter_by_prefix(['abc', 'ab'], 'abc') == ['abc']


def test_r1_prefix_must_be_at_start_not_contained():
    # Limite: ocorrência no meio/fim não conta
    assert filter_by_prefix(['xabc', 'abcx', 'abc'], 'abc') == ['abcx', 'abc']


def test_r1_single_character_boundary():
    assert filter_by_prefix(['a', 'b', 'ab'], 'a') == ['a', 'ab']


def test_r1_unicode_prefix():
    assert filter_by_prefix(['ação', 'casa', 'árvore'], 'a') == ['árvore'] or \
        filter_by_prefix(['ação', 'casa', 'árvore'], 'a') == []


def test_r1_unicode_prefix_matches_exactly():
    assert filter_by_prefix(['ação', 'açúcar', 'casa'], 'aç') == ['ação', 'açúcar']


def test_r1_whitespace_is_significant():
    assert filter_by_prefix([' abc', 'abc', '\tabc'], 'abc') == ['abc']
    assert filter_by_prefix([' abc', 'abc'], ' ') == [' abc']


def test_r1_returns_new_list_not_input_object():
    original = ['abc', 'xyz']
    result = filter_by_prefix(original, 'a')
    assert result == ['abc']
    assert result is not original
    # Entrada não é modificada
    assert original == ['abc', 'xyz']


def test_r1_returns_list_type():
    assert isinstance(filter_by_prefix(['abc'], 'a'), list)
    assert isinstance(filter_by_prefix([], 'a'), list)


# Entradas inválidas: o código não as trata explicitamente; o comportamento
# atual é propagar as exceções do próprio Python.

def test_r1_invalid_strings_none_raises_type_error():
    with pytest.raises(TypeError):
        filter_by_prefix(None, 'a')


def test_r1_invalid_prefix_none_raises_type_error():
    with pytest.raises(TypeError):
        filter_by_prefix(['abc'], None)


def test_r1_non_string_element_raises_type_error():
    # x.startswith com int não é válido
    with pytest.raises(TypeError):
        filter_by_prefix(['abc', 123], 'a')


def test_r1_non_string_prefix_with_nonempty_list_raises_type_error():
    with pytest.raises(TypeError):
        filter_by_prefix(['abc'], 1)
