"""Testes de regressão para all_prefixes.

Fixam o comportamento atual da função. Qualquer mudança que altere a saída
para estas entradas deve fazer os testes falharem.
"""
import pytest

from alvo import all_prefixes


# R1 — Retorna a lista de todos os prefixos da string de entrada,
# do mais curto para o mais longo.

def test_r1_exemplo_da_docstring():
    # Exemplo literal da docstring original.
    assert all_prefixes('abc') == ['a', 'ab', 'abc']


def test_r1_string_com_um_caractere():
    # Caminho com laço executando uma única iteração (limite inferior).
    assert all_prefixes('a') == ['a']


def test_r1_string_com_dois_caracteres():
    assert all_prefixes('ab') == ['a', 'ab']


def test_r1_string_com_varios_caracteres():
    assert all_prefixes('abcdef') == ['a', 'ab', 'abc', 'abcd', 'abcde', 'abcdef']


def test_r1_ordem_do_mais_curto_para_o_mais_longo():
    resultado = all_prefixes('xyz')
    comprimentos = [len(p) for p in resultado]
    assert comprimentos == sorted(comprimentos)
    assert comprimentos == [1, 2, 3]


def test_r1_cada_prefixo_e_inicio_da_entrada():
    entrada = 'python'
    resultado = all_prefixes(entrada)
    assert all(entrada.startswith(p) for p in resultado)


def test_r1_quantidade_de_prefixos_igual_ao_comprimento():
    entrada = 'regressao'
    assert len(all_prefixes(entrada)) == len(entrada)


def test_r1_ultimo_elemento_e_a_propria_string():
    entrada = 'teste'
    assert all_prefixes(entrada)[-1] == entrada


def test_r1_primeiro_elemento_e_o_primeiro_caractere():
    assert all_prefixes('hello')[0] == 'h'


def test_r1_string_vazia_retorna_lista_vazia():
    # Caminho em que o laço não executa (limite inferior do range).
    # Entrada tratada pelo código atual: retorna lista vazia.
    assert all_prefixes('') == []


def test_r1_caracteres_repetidos():
    assert all_prefixes('aaa') == ['a', 'aa', 'aaa']


def test_r1_caracteres_especiais_e_espacos():
    assert all_prefixes('a b!') == ['a', 'a ', 'a b', 'a b!']


def test_r1_caracteres_unicode():
    assert all_prefixes('çã') == ['ç', 'çã']


def test_r1_retorno_e_lista():
    resultado = all_prefixes('abc')
    assert isinstance(resultado, list)
    assert all(isinstance(p, str) for p in resultado)


def test_r1_nao_altera_a_string_de_entrada():
    entrada = 'abc'
    all_prefixes(entrada)
    assert entrada == 'abc'


def test_r1_chamadas_independentes_nao_compartilham_estado():
    # A lista de resultado é criada a cada chamada.
    primeira = all_prefixes('ab')
    segunda = all_prefixes('xy')
    assert primeira == ['a', 'ab']
    assert segunda == ['x', 'xy']


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ("", []),
        ("a", ["a"]),
        ("ab", ["a", "ab"]),
        ("abc", ["a", "ab", "abc"]),
        ("abcd", ["a", "ab", "abc", "abcd"]),
    ],
)
def test_r1_parametrizado_limites_de_comprimento(entrada, esperado):
    assert all_prefixes(entrada) == esperado
