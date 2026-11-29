import pytest
from alvo import prime_fib


# R1: exemplos da docstring


def test_r1_docstring_n1_returns_2():
    assert prime_fib(1) == 2


def test_r1_docstring_n2_returns_3():
    assert prime_fib(2) == 3


def test_r1_docstring_n3_returns_5():
    assert prime_fib(3) == 5


def test_r1_docstring_n4_returns_13():
    assert prime_fib(4) == 13


def test_r1_docstring_n5_returns_89():
    assert prime_fib(5) == 89


# R1: sequência completa de fibonaccis primos (valores atuais do código)


def test_r1_sequence_first_ten_terms():
    expected = [2, 3, 5, 13, 89, 233, 1597, 28657, 514229, 433494437]
    assert [prime_fib(i) for i in range(1, 11)] == expected


# R1: caminho do if is_prime(...) -> n -= 1 e do retorno f[-1]
# Fibonaccis não primos (0, 1, 8, 21, 34, ...) não devem contar.
# Ao pedir n=2, o código deve pular 2 (primo) -> 3 é o segundo primo de Fibonacci,
# mas 1 e 1 não são primos, então a contagem começa em 2 (F(3)).


def test_r1_non_prime_fibonaccis_are_skipped():
    # 0, 1, 1, 2(primo), 3(primo), 5(primo), 8, 13(primo)...
    # Garante que 8 e 21 não aparecem como resultados.
    results = [prime_fib(i) for i in range(1, 6)]
    assert 8 not in results
    assert 21 not in results
    assert 34 not in results


def test_r1_result_is_always_fibonacci_and_prime():
    fib = [0, 1]
    while len(fib) < 60:
        fib.append(fib[-1] + fib[-2])
    fib_set = set(fib)

    def is_prime(p):
        if p < 2:
            return False
        d = 2
        while d * d <= p:
            if p % d == 0:
                return False
            d += 1
        return True

    for i in range(1, 6):
        value = prime_fib(i)
        assert value in fib_set
        assert is_prime(value)


# R1: valores-limite de n (fronteira do laço "n -= 1" e "if n == 0")


def test_r1_boundary_n_equals_1_is_first_prime_fib():
    assert prime_fib(1) == 2


def test_r1_boundary_n_equals_2_is_second_prime_fib():
    assert prime_fib(2) == 3


def test_r1_boundary_increasing_n_returns_increasing_values():
    values = [prime_fib(i) for i in range(1, 8)]
    assert values == sorted(values)
    assert len(set(values)) == len(values)


# R1: entradas inválidas / fora do domínio
# O código atual não valida n. Com n=0, o primeiro primo de Fibonacci
# é retornado porque o laço só checa n == 0 após decrementar um primo.
# Valores negativos fazem o laço não terminar até encontrar um primo,
# e o retorno é o primeiro primo de Fibonacci encontrado.


def test_r1_n_zero_returns_first_prime_fib_current_behavior():
    assert prime_fib(0) == 2


def test_r1_n_negative_returns_first_prime_fib_current_behavior():
    assert prime_fib(-1) == 2


def test_r1_n_negative_large_returns_first_prime_fib_current_behavior():
    assert prime_fib(-100) == 2


# R1: tipos não inteiros (comportamento atual de tipagem dinâmica)


def test_r1_float_n_raises_type_error():
    with pytest.raises(TypeError):
        prime_fib(1.5)


def test_r1_string_n_raises_type_error():
    with pytest.raises(TypeError):
        prime_fib("3")


def test_r1_none_n_raises_type_error():
    with pytest.raises(TypeError):
        prime_fib(None)


# R1: determinismo — chamadas repetidas devem devolver o mesmo valor


def test_r1_deterministic_repeated_calls():
    assert prime_fib(5) == prime_fib(5) == 89
    assert prime_fib(3) == prime_fib(3) == 5


# Cobertura do caminho de is_prime com p < 2 (f[0]=0, f[1]=1 nunca entram
# como resultado, mas o ramo é exercitado pela inicialização do laço).
# Cobertura do ramo "p < 2 -> False": garantido porque 0 e 1 são avaliados
# antes do primeiro fib primo ser alcançado.


def test_r1_is_prime_branch_small_values_not_returned():
    # 0 e 1 não são primos; qualquer resultado >= 2 confirma o ramo p < 2 -> False
    assert prime_fib(1) >= 2


# Cobertura do laço "for k in range(2, min(...))":
# 4 é descartado pelo k=2 (4 % 2 == 0), 2 e 3 não têm divisores no range.


def test_r1_is_prime_detects_composite_fibonacci_as_non_prime():
    # F(6)=8 e F(9)=34 são compostos e devem ser ignorados
    results = [prime_fib(i) for i in range(1, 5)]
    assert 8 not in results
    assert 34 not in results


def test_r1_is_prime_accepts_small_primes_2_and_3():
    assert prime_fib(1) == 2
    assert prime_fib(2) == 3
