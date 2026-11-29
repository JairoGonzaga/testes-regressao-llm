import pytest
from alvo import even_odd_palindrome


# R1 — Exemplos da docstring

def test_r1_exemplo_1_n3():
    # Palíndromos: 1, 2, 3 -> pares: 1 (o 2), ímpares: 2 (1 e 3)
    assert even_odd_palindrome(3) == (1, 2)


def test_r1_exemplo_2_n12():
    # Palíndromos: 1..9, 11 -> pares: 2,4,6,8 (4); ímpares: 1,3,5,7,9,11 (6)
    assert even_odd_palindrome(12) == (4, 6)


# R1 — Valores-limite (fronteira inferior: n = 1)

def test_r1_limite_inferior_n1():
    # Único palíndromo: 1 (ímpar)
    assert even_odd_palindrome(1) == (0, 1)


def test_r1_limite_n2_inclui_primeiro_par():
    # Palíndromos: 1, 2 -> pares: 1; ímpares: 1
    assert even_odd_palindrome(2) == (1, 1)


# R1 — Fronteira superior da faixa de validade (n = 10^3)

def test_r1_limite_superior_n1000():
    # Palíndromos em [1, 1000]: 1..9 (9), 11..99 de dois dígitos (9),
    # 101..999 de três dígitos (90), e 1000 não é palíndromo.
    # Pares: 4 (dos de 1 dígito) + 45 (dos de 2 dígitos) + 45 (dos de 3 dígitos)
    # Ímpares: 5 + 45 + 45 = 95 ... ver cálculo abaixo
    # Contagem por tamanho:
    #   1 dígito: 1..9  -> 9 palíndromos: pares 4, ímpares 5
    #   2 dígitos: 11..99 (aa) -> 9 palíndromos: pares 4 (22,44,66,88), ímpares 5 (11,33,55,77,99)
    #   3 dígitos: aba com a em 1..9, b em 0..9 -> 90 palíndromos.
    #       Pares: a é par (4 opções) x b (5 pares) = 20 ; ímpares: 70 - ... ->
    #       a ímpar (5 opções) x b (10) = 50 ; a par (4) x b (10) = 40 ;
    #       paridade do palíndromo depende só do último dígito = a.
    #       Pares: a par -> 4 * 10 = 40 ; ímpares: a ímpar -> 5 * 10 = 50
    #   Total: pares = 4 + 4 + 40 = 48 ; ímpares = 5 + 5 + 50 = 60
    assert even_odd_palindrome(1000) == (48, 60)


# R1 — Paridade decidida pelo último dígito (ímpar/par em palíndromos de 2 dígitos)

def test_r1_palindromo_par_de_dois_digitos():
    # Palíndromos: 1..9, 11 -> pares: 2,4,6,8 ; ímpares: 1,3,5,7,9,11
    assert even_odd_palindrome(11) == (4, 6)


# R1 — Ponto de transição entre dígitos (9 -> 11)

def test_r1_transicao_para_dois_digitos():
    # Até 10: palíndromos 1..9 -> pares 4, ímpares 5
    assert even_odd_palindrome(10) == (4, 5)


# R1 — Monotonia: aumentar n nunca reduz as contagens

@pytest.mark.parametrize("n", [1, 5, 10, 50, 100])
def test_r1_contagens_nao_decrescem_com_n(n):
    par_a, impar_a = even_odd_palindrome(n)
    par_b, impar_b = even_odd_palindrome(n + 1)
    assert par_b >= par_a
    assert impar_b >= impar_a


# R1 — O retorno é uma tupla (par, ímpar)

def test_r1_retorno_e_tupla_de_dois_inteiros():
    resultado = even_odd_palindrome(12)
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2
    assert all(isinstance(x, int) for x in resultado)
