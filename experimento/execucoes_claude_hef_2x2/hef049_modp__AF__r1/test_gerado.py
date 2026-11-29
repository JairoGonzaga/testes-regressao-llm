import pytest
from alvo import modp


# R1 — Retorna 2^n mod p, conforme exemplos da docstring

def test_r1_exemplo_3_mod_5():
    # 2^3 = 8; 8 mod 5 = 3
    assert modp(3, 5) == 3


def test_r1_exemplo_grande_expoente_1101_mod_101():
    # Exemplo da docstring: 2^1101 mod 101 = 2
    assert modp(1101, 101) == 2


def test_r1_exemplo_zero_expoente_mod_101():
    # Qualquer potência elevada a 0 é 1 (dentro do módulo): 2^0 mod 101 = 1
    assert modp(0, 101) == 1


def test_r1_exemplo_3_mod_11():
    # 2^3 = 8; 8 mod 11 = 8
    assert modp(3, 11) == 8


def test_r1_exemplo_100_mod_101():
    # Exemplo da docstring: 2^100 mod 101 = 1
    assert modp(100, 101) == 1


def test_r1_resultado_sempre_menor_que_p():
    # O resultado de um módulo deve estar no intervalo [0, p)
    p = 7
    for n in range(0, 20):
        resultado = modp(n, p)
        assert 0 <= resultado < p


def test_r1_expoente_1_retorna_2_quando_p_maior_que_2():
    # 2^1 = 2; 2 mod p = 2 para p > 2
    assert modp(1, 5) == 2


def test_r1_p_igual_a_2_resultado_zero():
    # 2^n mod 2 = 0 para n >= 1
    assert modp(1, 2) == 0
    assert modp(5, 2) == 0


def test_r1_valor_grande_de_n_consistente_com_potenciacao_modular():
    # Verifica consistência com a potenciação modular nativa do Python
    assert modp(2000, 997) == pow(2, 2000, 997)
