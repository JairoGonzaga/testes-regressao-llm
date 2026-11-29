import pytest

from alvo import same_chars


# ---------------------------------------------------------------------------
# R1 — Verifica se duas palavras possuem exatamente o mesmo conjunto de caracteres
#      (comparação por set, ignorando repetições e ordem).
# ---------------------------------------------------------------------------


# Exemplos da docstring (True)
def test_r1_exemplo_docstring_true_com_repeticoes_e_ordem_diferente():
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc') is True


def test_r1_exemplo_docstring_true_s1_contem_s0_com_repeticoes():
    assert same_chars('abcd', 'dddddddabc') is True


def test_r1_exemplo_docstring_true_inversao_dos_argumentos():
    assert same_chars('dddddddabc', 'abcd') is True


# Exemplos da docstring (False)
def test_r1_exemplo_docstring_false_caractere_extra_em_s0():
    assert same_chars('eabcd', 'dddddddabc') is False


def test_r1_exemplo_docstring_false_caractere_extra_em_s1():
    assert same_chars('abcd', 'dddddddabce') is False


def test_r1_exemplo_docstring_false_conjuntos_diferentes_com_repeticoes():
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddddabc') is False


# ---------------------------------------------------------------------------
# Caminhos do código: única expressão `set(s0) == set(s1)`
# ---------------------------------------------------------------------------


def test_r1_retorno_true_quando_conjuntos_iguais_sem_repeticao():
    assert same_chars('abc', 'cba') is True


def test_r1_retorno_false_quando_conjuntos_diferentes_sem_repeticao():
    assert same_chars('abc', 'abd') is False


# ---------------------------------------------------------------------------
# Valores-limite
# ---------------------------------------------------------------------------


def test_r1_limite_ambas_strings_vazias_retorna_true():
    # set() == set() -> True
    assert same_chars('', '') is True


def test_r1_limite_uma_vazia_outra_nao_retorna_false():
    assert same_chars('', 'a') is False


def test_r1_limite_nao_vazia_com_vazia_invertida_retorna_false():
    assert same_chars('a', '') is False


def test_r1_limite_um_caractere_iguais_retorna_true():
    assert same_chars('a', 'a') is True


def test_r1_limite_um_caractere_diferentes_retorna_false():
    assert same_chars('a', 'b') is False


def test_r1_limite_mesmo_caractere_repetido_vs_unico_retorna_true():
    # Repetições não alteram o conjunto
    assert same_chars('aaaa', 'a') is True


def test_r1_limite_sensibilidade_a_maiusculas_retorna_false():
    # 'A' e 'a' são caracteres distintos para set()
    assert same_chars('abc', 'ABC') is False


def test_r1_limite_caso_misto_maiusculas_minusculas_retorna_false():
    assert same_chars('aB', 'ab') is False


def test_r1_limite_espacos_contam_como_caractere_retorna_false():
    assert same_chars('ab', 'a b') is False


def test_r1_limite_espacos_iguais_retorna_true():
    assert same_chars('a b', 'b a') is True


def test_r1_limite_unicode_caracteres_acentuados_distintos_retorna_false():
    assert same_chars('ação', 'acao') is False




# ---------------------------------------------------------------------------
# Entradas inválidas (comportamento atual: sem validação de tipo)
# ---------------------------------------------------------------------------


def test_r1_entrada_invalida_none_no_primeiro_argumento_levanta_typeerror():
    with pytest.raises(TypeError):
        same_chars(None, 'abc')


def test_r1_entrada_invalida_none_no_segundo_argumento_levanta_typeerror():
    with pytest.raises(TypeError):
        same_chars('abc', None)


def test_r1_entrada_invalida_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        same_chars(123, 'abc')


def test_r1_entrada_invalida_lista_aceita_por_set_e_compara_elementos():
    # set() aceita iteráveis; listas de caracteres são comparadas por conteúdo
    assert same_chars(['a', 'b'], 'ba') is True


def test_r1_entrada_invalida_lista_com_elemento_nao_hashable_levanta_typeerror():
    with pytest.raises(TypeError):
        same_chars([['a']], 'a')
