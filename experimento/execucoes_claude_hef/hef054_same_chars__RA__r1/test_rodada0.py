import pytest

from alvo import same_chars


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (comportamento principal)
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_1_mesmos_caracteres_com_repeticoes_diferentes():
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc') is True


def test_r1_docstring_exemplo_2_s1_contem_todos_os_caracteres_de_s0():
    assert same_chars('abcd', 'dddddddabc') is True


def test_r1_docstring_exemplo_3_ordem_invertida_tambem_retorna_true():
    assert same_chars('dddddddabc', 'abcd') is True


def test_r1_docstring_exemplo_4_caractere_extra_em_s0_retorna_false():
    assert same_chars('eabcd', 'dddddddabc') is False


def test_r1_docstring_exemplo_5_caractere_extra_em_s1_retorna_false():
    assert same_chars('abcd', 'dddddddabce') is False


def test_r1_docstring_exemplo_6_repeticoes_nao_mudam_o_resultado_quando_conjuntos_diferem():
    assert same_chars('eabcdzzzz', 'dddzzzzzzzddddabc') is False


# ---------------------------------------------------------------------------
# R1 — Comparação baseada em conjuntos (set): frequência é ignorada
# ---------------------------------------------------------------------------

def test_r1_frequencia_dos_caracteres_e_ignorada():
    assert same_chars('aab', 'ab') is True


def test_r1_multiplicidade_nao_importa_em_s1():
    assert same_chars('ab', 'aaabbb') is True


def test_r1_ambos_com_mesmo_conjunto_mesmo_com_frequencias_distintas():
    assert same_chars('abcabc', 'cbaaaa') is True


# ---------------------------------------------------------------------------
# R1 — Casos de igualdade trivial e simétricos
# ---------------------------------------------------------------------------

def test_r1_strings_identicas_retornam_true():
    assert same_chars('abc', 'abc') is True


def test_r1_mesma_string_com_um_caractere_retorna_true():
    assert same_chars('a', 'a') is True


def test_r1_simetria_ab_ba_true():
    assert same_chars('abc', 'cba') is True
    assert same_chars('cba', 'abc') is True


def test_r1_simetria_resultado_false_em_ambas_as_ordens():
    assert same_chars('abc', 'abcd') is False
    assert same_chars('abcd', 'abc') is False


# ---------------------------------------------------------------------------
# R1 — Valores-limite: strings vazias e de um caractere
# ---------------------------------------------------------------------------

def test_r1_ambas_vazias_retornam_true():
    assert same_chars('', '') is True


def test_r1_s0_vazia_s1_nao_vazia_retorna_false():
    assert same_chars('', 'a') is False


def test_r1_s1_vazia_s0_nao_vazia_retorna_false():
    assert same_chars('a', '') is False


def test_r1_um_caractere_diferente_retorna_false():
    assert same_chars('a', 'b') is False


def test_r1_um_caractere_repetido_em_s1_retorna_true():
    assert same_chars('a', 'aaaa') is True


# ---------------------------------------------------------------------------
# R1 — Sensibilidade a maiúsculas/minúsculas e caracteres especiais
# ---------------------------------------------------------------------------

def test_r1_diferenca_entre_maiusculas_e_minusculas_retorna_false():
    assert same_chars('abc', 'ABC') is False


def test_r1_caso_misto_diferente_retorna_false():
    assert same_chars('aBc', 'abc') is False


def test_r1_espaco_e_caractere_conta_como_elemento():
    assert same_chars('a b', 'ab') is False


def test_r1_digitos_e_letras_sao_comparados_como_caracteres():
    assert same_chars('a1', '1a') is True
    assert same_chars('a1', 'a') is False


def test_r1_caracteres_unicode_sao_comparados():
    assert same_chars('çã', 'ãç') is True
    assert same_chars('çã', 'ç') is False


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas: comportamento atual para tipos não-string
# (set() aceita qualquer iterável; a função não valida tipos)
# ---------------------------------------------------------------------------

def test_r1_lista_de_caracteres_equivale_a_string():
    assert same_chars(['a', 'b'], 'ba') is True


def test_r1_tupla_de_caracteres_equivale_a_string():
    assert same_chars(('a', 'b'), 'ab') is True


def test_r1_none_em_s0_levanta_type_error():
    with pytest.raises(TypeError):
        same_chars(None, 'abc')


def test_r1_none_em_s1_levanta_type_error():
    with pytest.raises(TypeError):
        same_chars('abc', None)


def test_r1_inteiro_em_s0_levanta_type_error():
    with pytest.raises(TypeError):
        same_chars(123, 'abc')


def test_r1_inteiro_em_s1_levanta_type_error():
    with pytest.raises(TypeError):
        same_chars('abc', 123)
