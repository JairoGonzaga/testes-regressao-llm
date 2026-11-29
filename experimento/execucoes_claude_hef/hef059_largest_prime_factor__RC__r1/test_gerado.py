import pytest
from alvo import largest_prime_factor


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_example_13195_returns_29():
    assert largest_prime_factor(13195) == 29


def test_r1_docstring_example_2048_returns_2():
    assert largest_prime_factor(2048) == 2


# ---------------------------------------------------------------------------
# R1 - Caminho do is_prime: k < 2 (retorna False)
# Como j começa em 2, is_prime(0) e is_prime(1) nunca são chamados com
# k < 2 pelo laço principal; o ramo k < 2 é alcançado apenas indiretamente.
# Testamos o comportamento observável: n = 2 (primo) - o único divisor é 2.
# ---------------------------------------------------------------------------

def test_r1_branch_k_less_than_2_not_reached_for_n_2():
    # n = 2: laço testa j=2 (primo), resultado 2
    assert largest_prime_factor(2) == 2


# ---------------------------------------------------------------------------
# R1 - Caminho do is_prime: k % i == 0 (retorna False)
# Ex.: 4 é divisível por 2 -> não primo, então não entra no max.
# ---------------------------------------------------------------------------

def test_r1_composite_divisor_is_excluded_from_result():
    # 12 = 2^2 * 3; divisores 2,3,4,6,12. Primos: 2,3 -> maior 3
    assert largest_prime_factor(12) == 3


def test_r1_composite_divisor_4_ignored_for_n_8():
    # 8 = 2^3; divisores 2,4,8. Só 2 é primo -> 2
    assert largest_prime_factor(8) == 2


# ---------------------------------------------------------------------------
# R1 - Caminho do is_prime: retorno True (divisor primo)
# ---------------------------------------------------------------------------

def test_r1_prime_divisor_is_included_in_result():
    # 15 = 3 * 5; primos divisores 3 e 5 -> 5
    assert largest_prime_factor(15) == 5


def test_r1_prime_divisor_largest_is_n_itself_when_prime_input():
    # Entrada primo: o próprio n é divisor primo
    assert largest_prime_factor(13) == 13


# ---------------------------------------------------------------------------
# R1 - Valores-limite do laço range(2, k - 1) em is_prime
# Para k = 3: range(2, 2) é vazio -> is_prime(3) = True (3 é primo).
# Para k = 4: range(2, 3) = [2] -> 4 % 2 == 0 -> False.
# Para k = 2: range(2, 1) vazio -> True.
# ---------------------------------------------------------------------------

def test_r1_is_prime_boundary_k_equals_2_prime():
    # n = 2 usa j=2; is_prime(2) = True
    assert largest_prime_factor(2) == 2


def test_r1_is_prime_boundary_k_equals_3_prime():
    # n = 3 usa j=3; range(2,2) vazio -> primo
    assert largest_prime_factor(3) == 3


def test_r1_is_prime_boundary_k_equals_4_composite():
    # n = 4: divisores 2,4; 4 não é primo (range(2,3) testa 2)
    assert largest_prime_factor(4) == 2


# ---------------------------------------------------------------------------
# R1 - Laço externo range(2, n + 1): valores-limite de n
# ---------------------------------------------------------------------------

def test_r1_outer_loop_lower_bound_n_2():
    assert largest_prime_factor(2) == 2


def test_r1_outer_loop_upper_bound_includes_n():
    # Quando n é primo, o laço deve alcançar j = n
    assert largest_prime_factor(97) == 97


def test_r1_outer_loop_does_not_include_beyond_n():
    # Resultado nunca excede n
    assert largest_prime_factor(100) == 5


# ---------------------------------------------------------------------------
# R1 - Ramo "n % j == 0" falso (j não divide n)
# ---------------------------------------------------------------------------

def test_r1_non_divisors_are_skipped():
    # 10: divisores 2 e 5 (primos). 3 não divide, é ignorado.
    assert largest_prime_factor(10) == 5


# ---------------------------------------------------------------------------
# R1 - max(largest, j): atualização e não atualização do maior
# ---------------------------------------------------------------------------

def test_r1_max_updates_when_larger_prime_found_later():
    # 2 aparece antes de 3 no laço; max deve atualizar para 3
    assert largest_prime_factor(6) == 3


def test_r1_max_keeps_larger_prime_found_earlier():
    # 3 * 7 = 21: laço encontra 3 e depois 7
    assert largest_prime_factor(21) == 7


def test_r1_max_with_repeated_prime_factor():
    # 18 = 2 * 3^2; maior primo 3
    assert largest_prime_factor(18) == 3


# ---------------------------------------------------------------------------
# R1 - Valor inicial largest = 1 (só observável se nenhum primo dividir n)
# Para n > 1 sempre existe ao menos um divisor primo, logo largest é
# sobrescrito. Testamos n = 1 como entrada fora da regra (ver abaixo).
# ---------------------------------------------------------------------------

def test_r1_initial_largest_one_for_n_1_returns_1():
    # Fora da pré-condição (n > 1), mas o código atual devolve 1
    assert largest_prime_factor(1) == 1


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas / fora da pré-condição (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_n_zero_returns_1():
    # range(2, 1) vazio -> largest permanece 1
    assert largest_prime_factor(0) == 1


def test_r1_n_negative_returns_1():
    # range(2, n + 1) vazio para n < 1 -> largest permanece 1
    assert largest_prime_factor(-7) == 1


# ---------------------------------------------------------------------------
# R1 - Casos adicionais de regressão
# ---------------------------------------------------------------------------

def test_r1_large_composite_value():
    # 600851475143 é o exemplo clássico do Project Euler (maior primo = 6857)
    assert largest_prime_factor(600851475143) == 6857


def test_r1_power_of_prime():
    # 3^4 = 81 -> maior primo 3
    assert largest_prime_factor(81) == 3


def test_r1_product_of_two_equal_primes():
    # 5 * 5 = 25 -> maior primo 5
    assert largest_prime_factor(25) == 5
