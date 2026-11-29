"""Testes de regressão para all_prefixes.

Fixam o comportamento atual da função. Qualquer mudança que altere
o resultado para estas entradas fará o teste falhar.
"""
import pytest

from alvo import all_prefixes


# R1 — Retorna a lista de todos os prefixos, do mais curto ao mais longo.

def test_r1_exemplo_da_docstring():
    assert all_prefixes('abc') == ['a', 'ab', 'abc']


def test_r1_ordem_do_mais_curto_ao_mais_longo():
    resultado = all_prefixes('abcd')
    assert resultado == sorted(resultado, key=len)
    assert [len(p) for p in resultado] == [1, 2, 3, 4]


def test_r1_cada_prefixo_e_inicio_da_string():
    s = 'python'
    resultado = all_prefixes(s)
    for prefixo in resultado:
        assert s.startswith(prefixo)


def test_r1_quantidade_de_prefixos_igual_ao_tamanho_da_string():
    s = 'regressao'
    assert len(all_prefixes(s)) == len(s)


def test_r1_ultimo_elemento_e_a_propria_string():
    assert all_prefixes('abc')[-1] == 'abc'


def test_r1_primeiro_elemento_e_o_primeiro_caractere():
    assert all_prefixes('abc')[0] == 'a'


# Caminhos de laço — entrada vazia (laço não executa) e entrada unitária.

def test_r1_entrada_vazia_retorna_lista_vazia():
    # Caminho em que o laço não é executado (len(string) == 0).
    assert all_prefixes('') == []


def test_r1_entrada_com_um_caractere_retorna_um_prefixo():
    # Valor-limite inferior não vazio: laço executa exatamente uma vez.
    assert all_prefixes('a') == ['a']


def test_r1_entrada_com_dois_caracteres_limite_do_laco():
    # Laço executa duas vezes.
    assert all_prefixes('ab') == ['a', 'ab']


# Casos com caracteres especiais e repetidos.

def test_r1_caracteres_repetidos_sao_tratados_como_prefixos_distintos():
    assert all_prefixes('aaa') == ['a', 'aa', 'aaa']


def test_r1_espacos_sao_preservados_nos_prefixos():
    assert all_prefixes('a b') == ['a', 'a ', 'a b']


def test_r1_unicode_e_tratado_por_caractere():
    assert all_prefixes('áé') == ['á', 'áé']


def test_r1_string_com_numeros_e_simbolos():
    assert all_prefixes('1!2') == ['1', '1!', '1!2']


# Tipos de retorno.

def test_r1_retorno_e_lista():
    assert isinstance(all_prefixes('abc'), list)


def test_r1_elementos_do_retorno_sao_strings():
    assert all(isinstance(p, str) for p in all_prefixes('abc'))


# Entradas que o código não valida explicitamente: o comportamento atual
# com None levanta TypeError ao calcular len(). Fixamos esse comportamento.

def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        all_prefixes(None)


def test_r1_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        all_prefixes(123)
