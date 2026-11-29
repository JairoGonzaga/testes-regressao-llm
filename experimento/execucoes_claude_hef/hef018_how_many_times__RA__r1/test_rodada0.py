import pytest

from alvo import how_many_times


# R1 — Contagem de ocorrências sobrepostas conforme a docstring


def test_r1_string_vazia_retorna_zero():
    # Caminho: laço não executa (len(string)=0 < len(substring))
    assert how_many_times('', 'a') == 0


def test_r1_exemplo_docstring_aaa_a_retorna_3():
    assert how_many_times('aaa', 'a') == 3


def test_r1_exemplo_docstring_aaaa_aa_retorna_3():
    # Ocorrências sobrepostas: índices 0, 1 e 2
    assert how_many_times('aaaa', 'aa') == 3


# R1 — Valores-limite do laço: range(len(string) - len(substring) + 1)


def test_r1_substring_igual_a_string_retorna_1():
    # Limite superior: len(string) - len(substring) + 1 == 1, uma única iteração
    assert how_many_times('abc', 'abc') == 1


def test_r1_substring_maior_que_string_retorna_0():
    # Limite inferior: range com valor negativo não itera
    assert how_many_times('ab', 'abc') == 0


def test_r1_substring_um_caractere_maior_que_string_retorna_0():
    assert how_many_times('a', 'aa') == 0


def test_r1_substring_com_tamanho_igual_ao_da_string_sem_match_retorna_0():
    assert how_many_times('abc', 'xyz') == 0


def test_r1_substring_com_tamanho_igual_ao_da_string_com_match_retorna_1():
    assert how_many_times('aaa', 'aaa') == 1


def test_r1_substring_com_um_caractere_a_mais_que_string_com_mesmos_caracteres_retorna_0():
    assert how_many_times('aa', 'aaa') == 0


# R1 — Caminho do if: match verdadeiro e falso


def test_r1_nenhuma_ocorrencia_retorna_0():
    # Caminho do if falso em todas as iterações
    assert how_many_times('abcdef', 'xyz') == 0


def test_r1_uma_ocorrencia_no_inicio_retorna_1():
    assert how_many_times('abcdef', 'abc') == 1


def test_r1_uma_ocorrencia_no_final_retorna_1():
    assert how_many_times('abcdef', 'def') == 1


def test_r1_uma_ocorrencia_no_meio_retorna_1():
    assert how_many_times('xxabcxx', 'abc') == 1


def test_r1_ocorrencias_nao_sobrepostas_retornam_contagem_correta():
    assert how_many_times('abcabcabc', 'abc') == 3


def test_r1_ocorrencias_sobrepostas_de_padrao_repetitivo():
    # 'abababa' com 'aba': índices 0, 2, 4
    assert how_many_times('abababa', 'aba') == 3


def test_r1_ocorrencias_intercaladas_com_outros_caracteres():
    assert how_many_times('abXabYab', 'ab') == 3


# R1 — Sensibilidade a maiúsculas/minúsculas (comparação de strings exata)


def test_r1_comparacao_e_sensivel_a_caixa():
    assert how_many_times('AaAa', 'aa') == 0


def test_r1_comparacao_exata_com_caixa_mista():
    assert how_many_times('aAaA', 'aA') == 2


# R1 — Substring vazia (entrada não tratada explicitamente pelas regras;
# comportamento atual: range(len(s)+1) com s[i:i] == '' sempre True)


def test_r1_substring_vazia_em_string_nao_vazia_retorna_len_mais_um():
    # Comportamento atual: len('abc') + 1 == 4 correspondências vazias
    assert how_many_times('abc', '') == 4


def test_r1_substring_vazia_em_string_vazia_retorna_1():
    # Comportamento atual: range(1) executa uma vez, '' == '' é True
    assert how_many_times('', '') == 1


# R1 — Entradas inválidas (tipos não tratados pelo código atual)


def test_r1_string_none_levanta_type_error():
    with pytest.raises(TypeError):
        how_many_times(None, 'a')


def test_r1_substring_none_levanta_type_error():
    with pytest.raises(TypeError):
        how_many_times('abc', None)


def test_r1_string_inteira_levanta_type_error():
    with pytest.raises(TypeError):
        how_many_times(123, 'a')


def test_r1_substring_inteira_levanta_type_error():
    with pytest.raises(TypeError):
        how_many_times('abc', 1)


# R1 — Caracteres Unicode


def test_r1_caracteres_unicode_sao_contados():
    assert how_many_times('ááá', 'á') == 3


def test_r1_emoji_contado_por_codepoint():
    assert how_many_times('😀😀😀', '😀') == 3
