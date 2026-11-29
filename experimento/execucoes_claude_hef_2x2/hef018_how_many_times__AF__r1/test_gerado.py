import pytest

from alvo import how_many_times


# R1 — Contagem de ocorrências de uma substring em uma string, incluindo casos sobrepostos.

def test_r1_empty_string_returns_zero():
    assert how_many_times('', 'a') == 0


def test_r1_overlapping_single_char_occurrences():
    assert how_many_times('aaa', 'a') == 3


def test_r1_overlapping_two_char_occurrences():
    assert how_many_times('aaaa', 'aa') == 3


def test_r1_non_overlapping_pattern_counted_once_each():
    assert how_many_times('abcabcabc', 'abc') == 3


def test_r1_substring_not_present_returns_zero():
    assert how_many_times('abcdef', 'xyz') == 0


def test_r1_substring_equal_to_string_returns_one():
    assert how_many_times('abc', 'abc') == 1


def test_r1_substring_longer_than_string_returns_zero():
    assert how_many_times('ab', 'abc') == 0


def test_r1_empty_substring_is_not_a_valid_match_counted_by_spec():
    # A especificação define apenas os exemplos fornecidos; nenhum comportamento
    # para substring vazia é garantido aqui, portanto não há asserção.
    pytest.skip("Comportamento com substring vazia não é definido pelas regras de negócio.")


def test_r1_overlapping_occurrences_in_mixed_string():
    assert how_many_times('ababa', 'aba') == 2
