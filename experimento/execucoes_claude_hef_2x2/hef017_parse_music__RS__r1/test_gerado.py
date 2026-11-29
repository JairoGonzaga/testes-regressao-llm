"""Testes de regressão para parse_music.

Fixam o comportamento atual (em produção) da função parse_music.
Qualquer mudança que altere esse comportamento deve fazer algum teste falhar.
"""
import pytest

from alvo import parse_music


# ---------------------------------------------------------------------------
# R1 — Mapeamento dos símbolos para duração em batidas
# ---------------------------------------------------------------------------

def test_r1_whole_note_o_lasts_four_beats():
    assert parse_music('o') == [4]


def test_r1_half_note_o_pipe_lasts_two_beats():
    assert parse_music('o|') == [2]


def test_r1_quarter_note_dot_pipe_lasts_one_beat():
    assert parse_music('.|') == [1]


def test_r1_docstring_example_is_preserved():
    assert parse_music('o o| .| o| o| .| .| .| .| o o') == [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]


def test_r1_each_symbol_maps_independently_in_sequence():
    assert parse_music('o|.|o') == [2]  # sem espaço: token único inválido -> ver R3
    assert parse_music('o .| o|') == [4, 1, 2]


def test_r1_repeated_same_symbol():
    assert parse_music('o o o') == [4, 4, 4]
    assert parse_music('o| o| o|') == [2, 2, 2]
    assert parse_music('.| .| .|') == [1, 1, 1]


# ---------------------------------------------------------------------------
# R2 — Separação de tokens por espaço simples (' ')
# ---------------------------------------------------------------------------

def test_r2_tokens_are_split_by_single_space():
    assert parse_music('o .|') == [4, 1]


def test_r2_multiple_consecutive_spaces_are_ignored():
    # Tokens vazios são descartados pelo filtro `if x`
    assert parse_music('o    .|') == [4, 1]


def test_r2_leading_space_is_ignored():
    assert parse_music(' o .|') == [4, 1]


def test_r2_trailing_space_is_ignored():
    assert parse_music('o .| ') == [4, 1]


def test_r2_leading_and_trailing_multiple_spaces_are_ignored():
    assert parse_music('   o .|   ') == [4, 1]


def test_r2_only_spaces_returns_empty_list():
    assert parse_music('     ') == []


# ---------------------------------------------------------------------------
# R3 — Entradas vazias e tratamento de casos limite
# ---------------------------------------------------------------------------

def test_r3_empty_string_returns_empty_list():
    assert parse_music('') == []


def test_r3_single_space_returns_empty_list():
    assert parse_music(' ') == []


def test_r3_unknown_token_raises_key_error():
    with pytest.raises(KeyError):
        parse_music('x')


def test_r3_unknown_token_among_valid_raises_key_error():
    with pytest.raises(KeyError):
        parse_music('o x .|')


def test_r3_token_without_space_separator_is_unknown():
    # 'o|.|' não é um símbolo válido -> KeyError
    with pytest.raises(KeyError):
        parse_music('o|.|')


def test_r3_token_o_pipe_without_space_is_not_split():
    # 'o|o' não é símbolo válido (não há separação por espaço)
    with pytest.raises(KeyError):
        parse_music('o|o')


def test_r3_lowercase_variants_are_case_sensitive_unknown():
    with pytest.raises(KeyError):
        parse_music('O')


def test_r3_pipe_only_is_unknown():
    with pytest.raises(KeyError):
        parse_music('|')


def test_r3_dot_only_is_unknown():
    with pytest.raises(KeyError):
        parse_music('.')


def test_r3_tab_is_not_a_separator_and_is_unknown():
    with pytest.raises(KeyError):
        parse_music('o\t.|')


def test_r3_newline_is_not_a_separator_and_is_unknown():
    with pytest.raises(KeyError):
        parse_music('o\n.|')


# ---------------------------------------------------------------------------
# R4 — Tipo e ordem do retorno
# ---------------------------------------------------------------------------

def test_r4_returns_list_type():
    assert isinstance(parse_music('o .|'), list)


def test_r4_elements_are_ints():
    result = parse_music('o o| .|')
    assert all(isinstance(v, int) for v in result)


def test_r4_preserves_input_order():
    assert parse_music('.| o| o') == [1, 2, 4]
    assert parse_music('o .| o|') == [4, 1, 2]


def test_r4_length_matches_number_of_tokens():
    assert len(parse_music('o o| .| o| o| .| .| .| .| o o')) == 11


def test_r4_each_call_returns_new_list():
    a = parse_music('o')
    b = parse_music('o')
    assert a == b
    assert a is not b
