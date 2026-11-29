import pytest

from alvo import largest_prime_factor


# ---------------------------------------------------------------------------
# R1 — Retorna o maior fator primo de n (n > 1, n não primo)
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_13195():
    # Exemplo da docstring: 13195 = 5 * 7 * 13 * 29
    assert largest_prime_factor(13195) == 29


def test_r1_exemplo_docstring_2048():
    # Exemplo da docstring: 2048 = 2^11
    assert largest_prime_factor(2048) == 2


def test_r1_composto_de_dois_primos_distintos():
    # 15 = 3 * 5 -> maior primo é 5
    assert largest_prime_factor(15) == 5


def test_r1_composto_de_dois_primos_ordem_inversa():
    # 35 = 5 * 7 -> maior primo é 7
    assert largest_prime_factor(35) == 7


def test_r1_potencia_de_primo_impar():
    # 27 = 3^3 -> maior primo é 3
    assert largest_prime_factor(27) == 3


def test_r1_quadrado_de_primo():
    # 49 = 7^2 -> maior primo é 7
    assert largest_prime_factor(49) == 7


def test_r1_primo_elevado_a_potencia_grande():
    # 2^20 -> maior primo é 2
    assert largest_prime_factor(2 ** 20) == 2


def test_r1_fator_primo_no_meio_da_faixa():
    # 6 = 2 * 3 -> maior primo é 3
    assert largest_prime_factor(6) == 3


def test_r1_muitos_fatores_repetidos():
    # 360 = 2^3 * 3^2 * 5 -> maior primo é 5
    assert largest_prime_factor(360) == 5


def test_r1_numero_grande_com_fator_primo_grande():
    # 600851475143 = 71 * 839 * 1471 * 6857 -> maior primo é 6857
    assert largest_prime_factor(600851475143) == 6857


# ---------------------------------------------------------------------------
# R1 — Valores-limite do menor composto válido (n = 4) e vizinhos
# ---------------------------------------------------------------------------

def test_r1_limite_menor_composto_quatro():
    # 4 = 2^2 -> maior primo é 2
    assert largest_prime_factor(4) == 2


def test_r1_limite_n_igual_a_tres_primo():
    # 3 é primo (fora da pré-condição); o código atual devolve 1
    # porque nenhum j em range(2, 4) divide 3 e é primo além do próprio 3.
    # Fixa o comportamento atual para entradas primas fora da pré-condição.
    assert largest_prime_factor(3) == 3


def test_r1_limite_n_igual_a_dois_primo():
    # 2 é primo; o código atual devolve 2 (j=2 divide 2 e é primo)
    assert largest_prime_factor(2) == 2


def test_r1_limite_n_igual_a_cinco_primo():
    # 5 é primo; comportamento atual devolve 5
    assert largest_prime_factor(5) == 5


# ---------------------------------------------------------------------------
# Comportamento de is_prime (ramo k < 2 e laço de divisão)
# Exercitado indiretamente: j começa em 2, então k < 2 nunca ocorre dentro
# do laço principal; testamos via entradas que causam divisão por primos.
# ---------------------------------------------------------------------------

def test_r1_is_prime_rejeita_composto_no_laco():
    # 12 = 2^2 * 3 -> j=4 divide 12 mas não é primo; resultado deve ser 3
    assert largest_prime_factor(12) == 3


def test_r1_is_prime_rejeita_quadrado_de_composto():
    # 36 = 2^2 * 3^2 -> j=6, 9, 12... não primos; maior primo é 3
    assert largest_prime_factor(36) == 3


def test_r1_is_prime_aceita_primo_grande_em_composto():
    # 77 = 7 * 11 -> maior primo é 11
    assert largest_prime_factor(77) == 11


def test_r1_is_prime_limite_k_igual_a_dois():
    # Quando j=2 é testado, is_prime(2): range(2, 1) vazio -> True
    # 10 = 2 * 5 -> maior primo é 5
    assert largest_prime_factor(10) == 5


def test_r1_is_prime_k_igual_a_tres():
    # is_prime(3): range(2, 2) vazio -> True
    # 21 = 3 * 7 -> maior primo é 7
    assert largest_prime_factor(21) == 7


# ---------------------------------------------------------------------------
# R1 — Caminho do max(): largest permanece 1 se nenhum divisor primo existir
# (n = 1 não satisfaz a pré-condição, mas o código atual devolve 1)
# ---------------------------------------------------------------------------

def test_r1_n_igual_a_um_retorna_um_pelo_laco_vazio():
    # range(2, 2) é vazio; largest permanece 1
    assert largest_prime_factor(1) == 1


def test_r1_n_igual_a_zero_retorna_um():
    # range(2, 1) é vazio; largest permanece 1
    assert largest_prime_factor(0) == 1


def test_r1_n_negativo_retorna_um():
    # range(2, n+1) com n negativo é vazio; largest permanece 1
    assert largest_prime_factor(-7) == 1


# ---------------------------------------------------------------------------
# Entradas inválidas / tipos não inteiros
# ---------------------------------------------------------------------------

def test_r1_entrada_float_lanca_type_error():
    # range() exige inteiros; n + 1 com float gera erro em range
    with pytest.raises(TypeError):
        largest_prime_factor(15.0)


def test_r1_entrada_none_lanca_type_error():
    with pytest.raises(TypeError):
        largest_prime_factor(None)


def test_r1_entrada_string_lanca_type_error():
    with pytest.raises(TypeError):
        largest_prime_factor("15")
