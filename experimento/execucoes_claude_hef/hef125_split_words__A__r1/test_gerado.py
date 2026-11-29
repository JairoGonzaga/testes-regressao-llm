import pytest
from alvo import split_words


# R1 — Se houver espaços em branco, dividir por espaços em branco.

def test_r1_split_on_whitespace_basic():
    # Exemplo da docstring: espaço separa as palavras, pontuação permanece
    assert split_words("Hello world!") == ["Hello", "world!"]


def test_r1_split_on_whitespace_multiple_words():
    assert split_words("one two three") == ["one", "two", "three"]


def test_r1_split_on_whitespace_tabs_and_newlines():
    # "whitespace" inclui tabulação e quebra de linha
    assert split_words("alpha\tbeta\ngamma") == ["alpha", "beta", "gamma"]


def test_r1_whitespace_takes_precedence_over_commas():
    # Havendo espaço, a divisão é por espaço, mesmo que existam vírgulas
    assert split_words("Hello, world!") == ["Hello,", "world!"]


# R1 — Se não houver espaços em branco, dividir por vírgulas.

def test_r1_split_on_commas_when_no_whitespace():
    # Exemplo da docstring
    assert split_words("Hello,world!") == ["Hello", "world!"]


def test_r1_split_on_commas_multiple_parts():
    assert split_words("a,b,c") == ["a", "b", "c"]


# R1 — Se não houver espaços nem vírgulas, retornar a quantidade de letras
# minúsculas de ordem ímpar no alfabeto (ord('a') = 0, ..., ord('z') = 25).
# Letras de ordem ímpar: b(1), d(3), f(5), h(7), j(9), l(11), n(13),
# p(15), r(17), t(19), v(21), x(23), z(25) -> 13 letras.

def test_r1_odd_order_lowercase_letters_example():
    # Exemplo da docstring: a(0) b(1) c(2) d(3) e(4) f(5) -> ímpares: b, d, f
    assert split_words("abcdef") == 3


def test_r1_odd_order_counts_only_odd_positions():
    # 'b' (1) e 'd' (3) são ímpares; 'a' (0), 'c' (2) não são
    assert split_words("abcd") == 2


def test_r1_odd_order_first_and_last_letters():
    # 'a' (0) não conta; 'z' (25) é ímpar e conta
    assert split_words("az") == 1


def test_r1_odd_order_all_odd_letters():
    # Todas as letras de ordem ímpar: b, d, f, h, j, l, n, p, r, t, v, x, z
    assert split_words("bdfhjlnprtvxz") == 13


def test_r1_odd_order_all_even_letters_returns_zero():
    # Letras de ordem par: a, c, e, g, i, k, m, o, q, s, u, w, y
    assert split_words("acegikmoqsuwy") == 0


def test_r1_odd_order_full_alphabet():
    # Alfabeto completo tem 13 letras de ordem ímpar
    assert split_words("abcdefghijklmnopqrstuvwxyz") == 13


def test_r1_odd_order_ignores_uppercase_letters():
    # Apenas letras minúsculas são contadas
    assert split_words("ABCDEF") == 0


def test_r1_odd_order_mixed_case_counts_only_lowercase():
    # 'b' e 'd' minúsculos contam; 'B' e 'D' maiúsculos não
    assert split_words("bBdD") == 2


def test_r1_odd_order_empty_string_returns_zero():
    # Sem espaços e sem vírgulas, e sem letras: zero letras de ordem ímpar
    assert split_words("") == 0


def test_r1_odd_order_non_letter_characters_ignored():
    # Dígitos e pontuação (sem espaço nem vírgula) não contam como letras
    assert split_words("b1d2f!") == 3
