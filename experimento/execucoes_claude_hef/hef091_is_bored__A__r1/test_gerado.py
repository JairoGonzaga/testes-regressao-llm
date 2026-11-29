import pytest
from alvo import is_bored


# R1 — Conta sentenças que começam com a palavra "I".
# Sentenças são delimitadas por '.', '?' ou '!'.


def test_r1_no_boredoms_in_plain_sentence():
    # Exemplo da docstring: nenhuma sentença começa com "I".
    assert is_bored("Hello world") == 0


def test_r1_one_boredom_after_other_sentences():
    # Exemplo da docstring: apenas a última sentença começa com "I".
    assert is_bored("The sky is blue. The sun is shining. I love this weather") == 1


def test_r1_boredom_as_first_sentence():
    # Sentença inicial começando com "I" deve ser contada.
    assert is_bored("I am bored. The sky is blue.") == 1


def test_r1_multiple_boredoms_separated_by_period():
    assert is_bored("I am tired. I want to sleep. The night is long.") == 2


def test_r1_question_mark_delimits_sentence():
    # '?' delimita sentenças: "I" após '?' inicia nova sentença.
    assert is_bored("Are you there? I am bored") == 1


def test_r1_exclamation_mark_delimits_sentence():
    # '!' delimita sentenças: "I" após '!' inicia nova sentença.
    assert is_bored("Wow! I cannot believe it. Yes") == 1


def test_r1_all_delimiters_mixed():
    assert is_bored("I start here! I ask why? I end. The end") == 3


def test_r1_word_starting_with_i_is_not_boredom():
    # A palavra deve ser exatamente "I", não apenas começar com "I".
    assert is_bored("Iron is strong. Island is far. It is fine.") == 0


def test_r1_lowercase_i_is_not_boredom():
    # A palavra "I" é a palavra exata; "i" minúsculo não é tratado como "I".
    assert is_bored("i am bored. the sky is blue.") == 0


def test_r1_word_i_not_at_sentence_start_is_not_counted():
    # "I" no meio da sentença não conta como início de sentença.
    assert is_bored("The sky is blue and I am happy. The sun shines.") == 0


def test_r1_empty_string_returns_zero():
    # Limite: sem sentenças, o resultado é zero.
    assert is_bored("") == 0


def test_r1_single_word_i_is_boredom():
    # Limite: sentença composta apenas pela palavra "I".
    assert is_bored("I") == 1


def test_r1_boredom_after_delimiter_without_space_context():
    # Sentença começando com "I" logo após '.' (sem espaço extra) deve ser contada.
    assert is_bored("Sky is blue.I am here") == 1


def test_r1_only_delimiters_returns_zero():
    # Limite: apenas delimitadores, nenhuma sentença com "I".
    assert is_bored("...!!!???") == 0
