import pytest
from alvo import is_multiply_prime


# R1 — Retorna True se o número for o produto de exatamente 3 primos (com repetição permitida), False caso contrário.
# Premissa de domínio: a < 100.

# --- Casos positivos (R1): produtos de 3 primos ---

def test_r1_produto_de_tres_primos_distintos_retorna_true():
    # 30 = 2 * 3 * 5 (exemplo da docstring)
    assert is_multiply_prime(30) is True


def test_r1_produto_de_tres_primos_com_repeticao_retorna_true():
    # 8 = 2 * 2 * 2
    assert is_multiply_prime(8) is True


def test_r1_produto_de_tres_primos_com_um_primo_repetido_retorna_true():
    # 12 = 2 * 2 * 3
    assert is_multiply_prime(12) is True


def test_r1_produto_de_tres_primos_maior_retorna_true():
    # 98 = 2 * 7 * 7
    assert is_multiply_prime(98) is True


def test_r1_produto_de_tres_primos_proximo_do_limite_retorna_true():
    # 95 = 5 * 19 (somente 2 primos) -> não é caso positivo; usar 94? 94 = 2*47 (2 primos) -> não.
    # Caso válido perto do limite: 90 = 2 * 3 * 3 * 5 (4 primos) -> não.
    # Caso válido: 75 = 3 * 5 * 5
    assert is_multiply_prime(75) is True


# --- Casos negativos (R1): não são produto de exatamente 3 primos ---

def test_r1_numero_primo_retorna_false():
    # 7 é primo: não é produto de 3 primos
    assert is_multiply_prime(7) is False


def test_r1_produto_de_dois_primos_retorna_false():
    # 6 = 2 * 3 (apenas 2 primos)
    assert is_multiply_prime(6) is False


def test_r1_produto_de_quatro_primos_retorna_false():
    # 16 = 2 * 2 * 2 * 2 (4 primos)
    assert is_multiply_prime(16) is False


def test_r1_produto_de_quatro_primos_distintos_retorna_false():
    # 210 excede o limite; usar 90 = 2 * 3 * 3 * 5 (4 primos, dentro de a < 100)
    assert is_multiply_prime(90) is False


# --- Valores-limite e fronteiras (R1) ---

def test_r1_um_retorna_false():
    # 1 não é produto de 3 primos
    assert is_multiply_prime(1) is False


def test_r1_zero_retorna_false():
    # 0 não é produto de 3 primos
    assert is_multiply_prime(0) is False


def test_r1_menor_produto_de_tres_primos_retorna_true():
    # 8 = 2 * 2 * 2 é o menor produto de 3 primos
    assert is_multiply_prime(8) is True


def test_r1_valor_imediatamente_abaixo_do_menor_produto_retorna_false():
    # 7 é o valor imediatamente abaixo de 8
    assert is_multiply_prime(7) is False


def test_r1_maior_valor_valido_sem_excecao_de_primos_retorna_false():
    # 99 = 3 * 3 * 11 é produto de 3 primos; 97 é primo -> False
    assert is_multiply_prime(97) is False


def test_r1_ultimo_valor_do_dominio_retorna_true():
    # 99 = 3 * 3 * 11 (maior valor do domínio a < 100)
    assert is_multiply_prime(99) is True


# --- Valores fora do domínio (premissa a < 100): comportamento não definido ---
# Nenhum teste de entrada fora do domínio é criado, pois as regras não definem o resultado.
</br>
