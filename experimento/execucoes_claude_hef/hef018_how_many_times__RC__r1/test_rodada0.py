import pytest

from alvo import how_many_times


# R1 — Contagem de ocorrências sobrepostas conforme a docstring


def test_r1_docstring_string_vazia_retorna_zero():
    # Exemplo da docstring: string vazia não contém substring não vazia
    assert how_many_times('', 'a') == 0


def test_r1_docstring_aaa_com_a_retorna_tres():
    # Exemplo da docstring: três ocorrências de 'a' em 'aaa'
    assert how_many_times('aaa', 'a') == 3


def test_r1_docstring_aaaa_com_aa_retorna_tres():
    # Exemplo da docstring: ocorrências sobrepostas de 'aa' em 'aaaa'
    assert how_many_times('aaaa', 'aa') == 3


# R1 — Caminhos e valores-limite do laço (range(len(string) - len(substring) + 1))


def test_r1_string_e_substring_iguais_retorna_um():
    # Limite: len(string) == len(substring) -> range com um único índice
    assert how_many_times('abc', 'abc') == 1


def test_r1_substring_mais_longa_que_string_retorna_zero():
    # Limite: len(substring) > len(string) -> range vazio
    assert how_many_times('ab', 'abc') == 0


def test_r1_substring_um_caractere_mais_longa_que_string_retorna_zero():
    # Limite: diferença de exatamente 1 -> range(0) ... range(len(string) - len(substring) + 1) == range(0)
    assert how_many_times('abc', 'abcd') == 0


def test_r1_substring_vazia_em_string_nao_vazia_retorna_len_mais_um():
    # Caso de borda: substring vazia casa em todas as posições 0..len(string)
    # range(len(string) + 1) e string[i:i] == '' sempre -> len(string) + 1 ocorrências
    assert how_many_times('abc', '') == 4


def test_r1_string_e_substring_vazias_retorna_um():
    # Caso de borda: range(1) e '' == '' -> uma ocorrência
    assert how_many_times('', '') == 1


def test_r1_substring_ausente_retorna_zero():
    # Caminho em que a comparação de fatia nunca é verdadeira
    assert how_many_times('abcdef', 'xyz') == 0


def test_r1_ocorrencia_unica_no_inicio():
    # Caminho em que a comparação é verdadeira apenas no índice 0
    assert how_many_times('abcdef', 'abc') == 1


def test_r1_ocorrencia_unica_no_fim():
    # Caminho em que a comparação é verdadeira apenas no último índice válido
    assert how_many_times('defabc', 'abc') == 1


def test_r1_ocorrencias_nao_sobrepostas_contadas_corretamente():
    # Múltiplas ocorrências separadas
    assert how_many_times('abcabcabc', 'abc') == 3


def test_r1_ocorrencias_sobrepostas_de_padrao_com_prefixo_repetido():
    # Sobreposição: 'abab' em 'ababab' ocorre nas posições 0 e 2
    assert how_many_times('ababab', 'abab') == 2


def test_r1_substring_com_um_caractere_diferente_do_restante():
    # Comparação de fatia falha para caracteres diferentes
    assert how_many_times('aaab', 'b') == 1


def test_r1_sensivel_a_maiusculas_e_minusculas():
    # A comparação é exata: 'A' não casa com 'a'
    assert how_many_times('aAaA', 'a') == 2


def test_r1_substring_maior_com_ocorrencias_sobrepostas_de_tres_caracteres():
    # Sobreposição com substring de três caracteres
    assert how_many_times('aaaaa', 'aaa') == 3
