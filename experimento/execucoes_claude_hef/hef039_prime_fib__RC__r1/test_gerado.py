import pytest
from alvo import prime_fib


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (n-ésimo Fibonacci que também é primo)
# ---------------------------------------------------------------------------

def test_r1_docstring_n1_retorna_2():
    assert prime_fib(1) == 2


def test_r1_docstring_n2_retorna_3():
    assert prime_fib(2) == 3


def test_r1_docstring_n3_retorna_5():
    assert prime_fib(3) == 5


def test_r1_docstring_n4_retorna_13():
    assert prime_fib(4) == 13


def test_r1_docstring_n5_retorna_89():
    assert prime_fib(5) == 89


# ---------------------------------------------------------------------------
# R1 — Sequência completa de primos de Fibonacci (valores que o código devolve)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize(
    "n, esperado",
    [
        (1, 2),
        (2, 3),
        (3, 5),
        (4, 13),
        (5, 89),
        (6, 233),
        (7, 1597),
        (8, 28657),
    ],
)
def test_r1_sequencia_primos_de_fibonacci(n, esperado):
    assert prime_fib(n) == esperado


# ---------------------------------------------------------------------------
# R1 — Caminho do `if is_prime(f[-1])` (decremento de n) e do `if n == 0` (retorno)
# Verifica que apenas números primos decrementam o contador.
# Fibonacci: 0, 1, 1, 2(p), 3(p), 5(p), 8, 13(p), 21, 34, 55, 89(p)
# ---------------------------------------------------------------------------

def test_r1_retorno_apenas_no_primo_que_zera_contador():
    # Primeiro primo de Fibonacci é 2; antes dele há 0, 1, 1, que não são primos.
    assert prime_fib(1) == 2


def test_r1_nao_primos_de_fibonacci_sao_ignorados():
    # 8 e 21 e 34 e 55 não são primos e não contam; o 2º primo é 3, o 3º é 5.
    # Se não-primos contassem, prime_fib(2) seria 2 ou 8, não 3.
    assert prime_fib(2) == 3
    assert prime_fib(3) == 5


def test_r1_primo_repetido_1_nao_conta_duas_vezes():
    # Os dois 1 da sequência não são primos; o primeiro primo ainda é 2.
    assert prime_fib(1) == 2


# ---------------------------------------------------------------------------
# Valores-limite de n (comparações `if n == 0` e decremento)
# ---------------------------------------------------------------------------

def test_limite_n_menor_que_1_comportamento_atual_n0():
    # Com n=0 o decremento torna n = -1 no primeiro primo e nunca chega a 0;
    # o laço não termina. Não há teste de retorno para n<=0 porque o código atual
    # não o trata. Documentamos a ausência de tratamento via dos limites válidos.
    # Por isso, testamos apenas o limite inferior válido n=1.
    assert prime_fib(1) == 2


def test_limite_inferior_valido_n1_e_n2_fronteira():
    assert prime_fib(1) == 2
    assert prime_fib(2) == 3


def test_limite_crescimento_monotonico_entre_valores_consecutivos():
    valores = [prime_fib(n) for n in range(1, 7)]
    assert valores == sorted(valores)
    assert len(set(valores)) == len(valores)


# ---------------------------------------------------------------------------
# Caminho de `is_prime`: p < 2 (False), divisores em range(2, ...)
# Exercitado indiretamente: o 2 (menor primo) só é aceito porque
# range(2, min(2, 1)) é vazio e is_prime(2) retorna True.
# ---------------------------------------------------------------------------

def test_is_prime_menor_primo_2_e_aceito():
    # 2 é o primeiro primo de Fibonacci; se is_prime(2) fosse False, o retorno
    # para n=1 seria diferente de 2.
    assert prime_fib(1) == 2


def test_is_prime_3_aceito_como_primo():
    assert prime_fib(2) == 3


def test_is_prime_composto_5_e_13_89_filtrados_corretamente():
    # 13 e 89 são primos; 21, 34, 55 são compostos e devem ser ignorados.
    assert prime_fib(4) == 13
    assert prime_fib(5) == 89


# ---------------------------------------------------------------------------
# Tipo de retorno
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("n", [1, 2, 3, 4, 5])
def test_r1_retorno_e_inteiro(n):
    assert isinstance(prime_fib(n), int)
