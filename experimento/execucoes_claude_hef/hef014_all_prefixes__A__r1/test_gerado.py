import pytest
from alvo import all_prefixes


# R1 — Retorna a lista de todos os prefixos da string de entrada,
# do mais curto ao mais longo.

def test_r1_exemplo_da_docstring():
    # Caso exemplo explícito da docstring
    assert all_prefixes('abc') == ['a', 'ab', 'abc']


def test_r1_string_com_um_caractere():
    # Fronteira: uma única letra gera apenas um prefixo (ela mesma)
    assert all_prefixes('a') == ['a']


def test_r1_ordem_do_mais_curto_ao_mais_longo():
    # Verifica a ordenação: cada elemento é estritamente mais longo que o anterior
    resultado = all_prefixes('hello')
    comprimentos = [len(p) for p in resultado]
    assert comprimentos == sorted(comprimentos)
    assert comprimentos == list(range(1, len('hello') + 1))


def test_r1_cada_prefixo_e_inicio_da_string():
    # Cada item deve ser o início da string original
    entrada = 'python'
    for prefixo in all_prefixes(entrada):
        assert entrada.startswith(prefixo)


def test_r1_quantidade_de_prefixos_igual_ao_tamanho():
    # Uma string de n caracteres produz n prefixos não vazios
    entrada = 'abcdef'
    assert len(all_prefixes(entrada)) == len(entrada)


def test_r1_ultimo_prefixo_e_a_propria_string():
    entrada = 'mundo'
    assert all_prefixes(entrada)[-1] == entrada


def test_r1_caracteres_repetidos():
    # Caracteres repetidos não alteram a regra: prefixos continuam sendo os cortes
    assert all_prefixes('aaa') == ['a', 'aa', 'aaa']


def test_r1_string_vazia():
    # Fronteira: string vazia não possui prefixos não vazios
    assert all_prefixes('') == []
