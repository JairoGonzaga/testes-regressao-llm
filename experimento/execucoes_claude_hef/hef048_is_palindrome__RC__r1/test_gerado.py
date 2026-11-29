import pytest

from alvo import is_palindrome


# R1 — Verifica se a string fornecida é um palíndromo (exemplos da docstring)

def test_r1_empty_string_is_palindrome():
    # Caminho: laço não executa (len == 0), retorna True
    assert is_palindrome('') is True


def test_r1_odd_length_palindrome_aba():
    assert is_palindrome('aba') is True


def test_r1_all_same_characters_aaaaa():
    assert is_palindrome('aaaaa') is True


def test_r1_non_palindrome_zbcd():
    # Caminho: primeiro caractere diferente -> retorna False
    assert is_palindrome('zbcd') is False


# R1 — Caminhos e valores-limite do laço e da comparação

def test_r1_single_character_is_palindrome():
    # Limite: len == 1, laço executa uma vez comparando o caractere com ele mesmo
    assert is_palindrome('a') is True


def test_r1_two_equal_characters_is_palindrome():
    # Limite: comprimento par mínimo, todas as comparações iguais
    assert is_palindrome('aa') is True


def test_r1_two_different_characters_is_not_palindrome():
    # Limite: comprimento par, primeira comparação falha
    assert is_palindrome('ab') is False


def test_r1_even_length_palindrome():
    assert is_palindrome('abba') is True


def test_r1_even_length_non_palindrome_fails_on_middle_pair():
    # Diferença apenas no par central: laço só falha na metade mais próxima do centro
    assert is_palindrome('abca') is False


def test_r1_mismatch_only_on_last_pair():
    # Diferença apenas no primeiro/último caractere: falha na primeira iteração
    assert is_palindrome('abcb') is False


def test_r1_mismatch_at_second_position_only():
    # 'abcdcbx' -> primeiro e último diferem; checa caminho de retorno False
    assert is_palindrome('abcdcbx') is False


def test_r1_odd_length_palindrome_with_longer_content():
    # Palíndromo ímpar maior, o caractere central é comparado com ele mesmo
    assert is_palindrome('racecar') is True




def test_r1_case_sensitive_uppercase_vs_lowercase():
    # Comparação é por caractere exato: 'A' != 'a'; o código atual é sensível a caixa
    assert is_palindrome('Aa') is False
    assert is_palindrome('aA') is False


def test_r1_case_sensitive_mixed_string():
    assert is_palindrome('Racecar') is False


def test_r1_whitespace_is_significant():
    # Espaços não são ignorados pelo código atual
    assert is_palindrome('a a') is True
    assert is_palindrome('a  a') is True
    assert is_palindrome('ab a') is False


def test_r1_digits_and_symbols_are_compared_literally():
    assert is_palindrome('12321') is True
    assert is_palindrome('1232') is False
    assert is_palindrome('!@!') is True


def test_r1_unicode_characters():
    assert is_palindrome('ação') is False
    assert is_palindrome('ótó') is True


def test_r1_returns_bool_type_true():
    result = is_palindrome('aba')
    assert isinstance(result, bool)
    assert result is True


def test_r1_returns_bool_type_false():
    result = is_palindrome('zbcd')
    assert isinstance(result, bool)
    assert result is False


@pytest.mark.parametrize(
    "text, expected",
    [
        ('', True),
        ('a', True),
        ('aa', True),
        ('ab', False),
        ('aba', True),
        ('aaaaa', True),
        ('zbcd', False),
        ('abba', True),
        ('abca', False),
    ],
)
def test_r1_parametrized_regression_table(text, expected):
    assert is_palindrome(text) is expected


# Entradas inválidas: o código atual não valida tipo.
# Com None, len(None) lança TypeError ao ser chamado.

def test_r1_none_input_raises_type_error():
    with pytest.raises(TypeError):
        is_palindrome(None)


def test_r1_integer_input_raises_type_error():
    # len(12321) não é suportado por int -> TypeError
    with pytest.raises(TypeError):
        is_palindrome(12321)


def test_r1_list_input_is_accepted_by_duck_typing():
    # Listas também funcionam (indexação e len), comportamento atual preservado
    assert is_palindrome([1, 2, 1]) is True
    assert is_palindrome([1, 2, 3]) is False
