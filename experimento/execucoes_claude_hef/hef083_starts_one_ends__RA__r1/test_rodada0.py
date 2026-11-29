"""Testes de regressão para starts_one_ends.

Fixam o comportamento atual do código em produção:
- n == 1 retorna 1
- n >= 2 retorna 18 * 10**(n-2)
"""

import pytest

from alvo import starts_one_ends


# R1 — Contagem de inteiros positivos de n dígitos que começam ou terminam com 1

def test_r1_n_igual_1_retorna_1():
    # Caminho do if (n == 1): único número de 1 dígito que começa/termina com 1 é o próprio 1
    assert starts_one_ends(1) == 1


def test_r1_n_igual_2_retorna_18():
    # Caminho do return geral com expoente 0: 18 * 10**0
    assert starts_one_ends(2) == 18


def test_r1_n_igual_3_retorna_180():
    # 18 * 10**1
    assert starts_one_ends(3) == 180


def test_r1_n_igual_4_retorna_1800():
    # 18 * 10**2
    assert starts_one_ends(4) == 1800


def test_r1_n_igual_5_retorna_18000():
    # 18 * 10**3
    assert starts_one_ends(5) == 18000


def test_r1_n_igual_10_retorna_18_vezes_10_elevado_a_8():
    assert starts_one_ends(10) == 18 * 10**8


def test_r1_n_grande_retorna_valor_exato():
    # Inteiros arbitrariamente grandes: fixa a fórmula em um caso de alta ordem
    assert starts_one_ends(20) == 18 * 10**18


# R1 — Valores-limite ao redor da comparação n == 1

def test_r1_limite_inferior_n_igual_1_usa_ramo_if():
    # Fronteira exata da comparação n == 1 (lado verdadeiro)
    assert starts_one_ends(1) == 1


def test_r1_limite_n_igual_2_sai_do_ramo_if():
    # Fronteira exata da comparação n == 1 (lado falso, primeiro valor)
    # Garante que n == 2 não seja confundido com o caso especial
    assert starts_one_ends(2) != 1
    assert starts_one_ends(2) == 18


def test_r1_ramo_geral_difere_do_ramo_especial_em_n_1_e_2():
    # Compara explicitamente os dois caminhos ao redor da fronteira
    assert starts_one_ends(1) == 1
    assert starts_one_ends(2) == 18


# R1 — Entradas inválidas (comportamento atual: sem validação explícita)

def test_r1_n_zero_retorna_valor_da_formula_com_expoente_negativo():
    # Para n == 0, o código cai no ramo geral: 18 * 10**(-2) = 0.18 (float)
    # Fixa o comportamento atual, mesmo sendo fora do domínio (n positivo)
    assert starts_one_ends(0) == pytest.approx(0.18)


def test_r1_n_negativo_retorna_valor_da_formula_com_expoente_menor():
    # n = -1: 18 * 10**(-3) = 0.018 (float)
    assert starts_one_ends(-1) == pytest.approx(0.018)


def test_r1_n_negativo_maior_magnitude_segue_a_formula():
    # n = -5: 18 * 10**(-7)
    assert starts_one_ends(-5) == pytest.approx(18 * 10**-7)


def test_r1_n_float_inteiro_segue_a_formula():
    # n = 3.0 não é tratado como caso especial (3.0 != 1 é False, mas 3.0 != 1 é True);
    # expoente float produz float
    assert starts_one_ends(3.0) == pytest.approx(180.0)


def test_r1_n_float_igual_a_1_usa_ramo_especial():
    # 1.0 == 1 é True em Python: cai no ramo especial e retorna int 1
    assert starts_one_ends(1.0) == 1


def test_r1_n_float_nao_inteiro_segue_a_formula():
    # n = 2.5: expoente fracionário, resultado float
    assert starts_one_ends(2.5) == pytest.approx(18 * 10**0.5)


def test_r1_n_none_levanta_type_error():
    # None não suporta comparação com int nem aritmética: TypeError
    with pytest.raises(TypeError):
        starts_one_ends(None)


def test_r1_n_string_levanta_type_error():
    # str - int não é suportado: TypeError
    with pytest.raises(TypeError):
        starts_one_ends("3")
