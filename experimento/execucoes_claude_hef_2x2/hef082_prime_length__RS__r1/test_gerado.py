import pytest
from alvo import prime_length


# R1 - Retorna True se o comprimento da string for primo, False caso contrário.

# --- Exemplos da docstring ---

def test_r1_exemplo_hello_comprimento_5_primo():
    assert prime_length('Hello') is True


def test_r1_exemplo_abcdcba_comprimento_7_primo():
    assert prime_length('abcdcba') is True


def test_r1_exemplo_kittens_comprimento_7_primo():
    assert prime_length('kittens') is True


def test_r1_exemplo_orange_comprimento_6_nao_primo():
    assert prime_length('orange') is False


# --- Caminho: l == 0 (string vazia) -> False ---

def test_r1_comprimento_zero_retorna_false():
    assert prime_length('') is False


# --- Caminho: l == 1 -> False ---

def test_r1_comprimento_um_retorna_false():
    assert prime_length('a') is False


# --- Limite inferior do primeiro primo (l == 2) ---

def test_r1_comprimento_dois_primo_retorna_true():
    assert prime_length('ab') is True


def test_r1_comprimento_tres_primo_retorna_true():
    assert prime_length('abc') is True


def test_r1_comprimento_quatro_nao_primo_retorna_false():
    # 4 é divisível por 2 -> o laço retorna False no primeiro divisor
    assert prime_length('abcd') is False


# --- Valores compostos pequenos (divisor encontrado no laço) ---

@pytest.mark.parametrize("comprimento", [4, 6, 8, 9, 10, 12, 15, 16, 21, 25, 49])
def test_r1_comprimento_composto_retorna_false(comprimento):
    assert prime_length('x' * comprimento) is False


# --- Valores primos (laço percorre todo o range sem divisor) ---

@pytest.mark.parametrize("comprimento", [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47])
def test_r1_comprimento_primo_retorna_true(comprimento):
    assert prime_length('x' * comprimento) is True


# --- Limites ao redor de quadrados perfeitos (divisor == raiz) ---

def test_r1_quadrado_perfeito_9_retorna_false():
    assert prime_length('x' * 9) is False


def test_r1_quadrado_perfeito_25_retorna_false():
    assert prime_length('x' * 25) is False


def test_r1_vizinho_do_quadrado_8_retorna_false():
    assert prime_length('x' * 8) is False


def test_r1_vizinho_do_quadrado_10_retorna_false():
    assert prime_length('x' * 10) is False


# --- Comprimentos grandes primos e compostos ---

def test_r1_comprimento_grande_primo_101_retorna_true():
    assert prime_length('x' * 101) is True


def test_r1_comprimento_grande_composto_100_retorna_false():
    assert prime_length('x' * 100) is False


# --- Conteúdo da string não altera o resultado (apenas o comprimento importa) ---

def test_r1_conteudo_nao_altera_resultado_primo():
    assert prime_length('   ') is True  # 3 espaços, comprimento 3


def test_r1_conteudo_unicode_comprimento_primo():
    assert prime_length('çãõéê') is True  # comprimento 5


def test_r1_conteudo_unicode_comprimento_composto():
    assert prime_length('çãõé') is False  # comprimento 4


# --- Tipo de retorno deve ser bool estrito ---

@pytest.mark.parametrize("entrada", ['', 'a', 'ab', 'abcd', 'abcde'])
def test_r1_retorno_e_do_tipo_bool(entrada):
    assert isinstance(prime_length(entrada), bool)
