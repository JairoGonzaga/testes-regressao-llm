import pytest
from alvo import prime_length


# R1 - Retorna True se o comprimento da string for primo, False caso contrário.

# Exemplos da docstring
def test_r1_exemplo_hello_comprimento_5_primo():
    assert prime_length('Hello') is True


def test_r1_exemplo_abcdcba_comprimento_7_primo():
    assert prime_length('abcdcba') is True


def test_r1_exemplo_kittens_comprimento_7_primo():
    assert prime_length('kittens') is True


def test_r1_exemplo_orange_comprimento_6_nao_primo():
    assert prime_length('orange') is False


# Caminho: l == 0 (string vazia) -> False
def test_r1_string_vazia_retorna_false():
    assert prime_length('') is False


# Caminho: l == 1 -> False (1 não é primo)
def test_r1_comprimento_1_retorna_false():
    assert prime_length('a') is False


# Limite inferior: l == 2 é o menor primo -> laço range(2, 2) vazio -> True
def test_r1_comprimento_2_menor_primo_retorna_true():
    assert prime_length('ab') is True


# Limite: l == 3 (primo ímpar) -> laço range(2, 3) testa só 2 -> True
def test_r1_comprimento_3_primo_retorna_true():
    assert prime_length('abc') is True


# Limite: l == 4 (menor composto par, divisível por 2) -> False
def test_r1_comprimento_4_composto_retorna_false():
    assert prime_length('abcd') is False


# Limite: l == 9 (quadrado de primo ímpar, divisível por 3) -> False
def test_r1_comprimento_9_composto_quadrado_retorna_false():
    assert prime_length('a' * 9) is False


# Limite: l == 25 (quadrado de primo, divisível por 5) -> False
def test_r1_comprimento_25_composto_quadrado_retorna_false():
    assert prime_length('a' * 25) is False


# Primos maiores (sem divisor até l-1)
def test_r1_comprimento_11_primo_retorna_true():
    assert prime_length('a' * 11) is True


def test_r1_comprimento_13_primo_retorna_true():
    assert prime_length('a' * 13) is True


def test_r1_comprimento_97_primo_grande_retorna_true():
    assert prime_length('a' * 97) is True


# Compostos com divisor próximo ao fim do intervalo testado
def test_r1_comprimento_49_composto_retorna_false():
    assert prime_length('a' * 49) is False


def test_r1_comprimento_91_composto_7x13_retorna_false():
    assert prime_length('a' * 91) is False


# Caminho: laço encontra divisor logo na primeira iteração (l par)
def test_r1_comprimento_6_divisivel_por_2_retorna_false():
    assert prime_length('orange') is False


# Entradas com caracteres especiais / espaços / unicode contam pelo len()
def test_r1_string_com_espacos_conta_caracteres():
    # 'a b c' tem comprimento 5 (primo)
    assert prime_length('a b c') is True


def test_r1_string_unicode_conta_codepoints():
    # 'ção' tem comprimento 3 (primo)
    assert prime_length('ção') is True


def test_r1_string_com_emoji_comprimento_composto():
    # 'ab😀' tem comprimento 3 (primo); 'ab😀c' tem comprimento 4 (composto)
    assert prime_length('ab😀') is True
    assert prime_length('ab😀c') is False


# Entradas inválidas: o código não as trata explicitamente.
# len(None) levanta TypeError; mantemos esse comportamento atual.
def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        prime_length(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        prime_length(5)


def test_r1_entrada_lista_comprimento_primo_retorna_true():
    # len() funciona em qualquer sequência: lista de 5 elementos -> primo
    assert prime_length([1, 2, 3, 4, 5]) is True
