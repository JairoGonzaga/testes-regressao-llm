import pytest
from alvo import prime_length


# R1 — Retorna True quando o comprimento da string é primo, False caso contrário.
# Exemplos da docstring.

def test_r1_exemplo_hello_comprimento_5_primo():
    assert prime_length('Hello') is True


def test_r1_exemplo_abcdcba_comprimento_7_primo():
    assert prime_length('abcdcba') is True


def test_r1_exemplo_kittens_comprimento_7_primo():
    assert prime_length('kittens') is True


def test_r1_exemplo_orange_comprimento_6_nao_primo():
    assert prime_length('orange') is False


# R1 — Fronteiras: comprimentos 0 e 1 não são primos.

def test_r1_comprimento_0_nao_primo():
    assert prime_length('') is False


def test_r1_comprimento_1_nao_primo():
    assert prime_length('a') is False


# R1 — Menor primo (2) e primos seguintes.

def test_r1_comprimento_2_primo_menor_primo():
    assert prime_length('ab') is True


def test_r1_comprimento_3_primo():
    assert prime_length('abc') is True


def test_r1_comprimento_4_nao_primo():
    assert prime_length('abcd') is False


# R1 — Comprimentos compostos próximos a primos.

@pytest.mark.parametrize("comprimento", [4, 6, 8, 9, 10, 12, 15, 21, 25])
def test_r1_comprimentos_compostos_retornam_false(comprimento):
    assert prime_length('a' * comprimento) is False


# R1 — Comprimentos primos maiores.

@pytest.mark.parametrize("comprimento", [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31])
def test_r1_comprimentos_primos_retornam_true(comprimento):
    assert prime_length('a' * comprimento) is True


# R1 — O resultado depende apenas do comprimento, não do conteúdo da string.

def test_r1_conteudo_nao_altera_resultado_para_mesmo_comprimento():
    assert prime_length('xyz') is prime_length('!@#') is True
    assert prime_length('abcd') is prime_length('wxyz') is False


# R1 — Retorno é do tipo booleano.

def test_r1_retorno_e_booleano_para_primo():
    assert isinstance(prime_length('abc'), bool)


def test_r1_retorno_e_booleano_para_nao_primo():
    assert isinstance(prime_length('abcd'), bool)
