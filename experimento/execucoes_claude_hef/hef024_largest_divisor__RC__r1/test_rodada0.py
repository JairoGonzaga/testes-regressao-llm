import pytest

from alvo import largest_divisor


# R1 — Para um n dado, retorna o maior divisor de n que seja menor que n.


def test_r1_exemplo_da_docstring():
    # Caso documentado na docstring: 15 -> 5
    assert largest_divisor(15) == 5


def test_r1_menor_entrada_positiva_dois():
    # n=2: laço percorre 1, 0. 0 não é divisor válido (ZeroDivisionError se testado);
    # o primeiro i que satisfaz n % i == 0 e i < n é 1.
    assert largest_divisor(2) == 1


def test_r1_n_primo_retorna_um():
    # Para primos, o único divisor próprio é 1.
    assert largest_divisor(7) == 1
    assert largest_divisor(13) == 1


def test_r1_n_composto_par():
    # 10 -> divisores próprios: 1, 2, 5 -> maior é 5
    assert largest_divisor(10) == 5


def test_r1_n_potencia_de_dois():
    # 16 -> divisores próprios: 1, 2, 4, 8 -> maior é 8
    assert largest_divisor(16) == 8


def test_r1_quadrado_perfeito():
    # 9 -> divisores próprios: 1, 3 -> maior é 3
    assert largest_divisor(9) == 3


def test_r1_n_composto_multiplos_fatores():
    # 100 -> maior divisor próprio é 50
    assert largest_divisor(100) == 50


def test_r1_resultado_sempre_menor_que_n():
    # Propriedade: o resultado é estritamente menor que n (para n >= 2)
    for n in range(2, 60):
        assert largest_divisor(n) < n


def test_r1_resultado_divide_n():
    # Propriedade: o resultado divide n exatamente
    for n in range(2, 60):
        assert n % largest_divisor(n) == 0


def test_r1_valores_grandes():
    assert largest_divisor(1000) == 500
    assert largest_divisor(1_000_003) == 1  # primo


def test_r1_limite_superior_da_busca():
    # O maior divisor próprio de n (n composto) é sempre <= n // 2
    for n in range(4, 100):
        if any(n % d == 0 for d in range(2, n)):
            assert largest_divisor(n) <= n // 2


# Limites e entradas inválidas (comportamento atual do código)


def test_r1_n_igual_a_um_levanta_zero_division_error():
    # range(1) -> i = 0 -> n % 0 levanta ZeroDivisionError
    with pytest.raises(ZeroDivisionError):
        largest_divisor(1)


def test_r1_n_igual_a_zero_nao_retorna_valor():
    # range(0) é vazio: o laço não executa e a função retorna None
    assert largest_divisor(0) is None


def test_r1_n_negativo_nao_retorna_valor():
    # range(-5) é vazio: o laço não executa e a função retorna None
    assert largest_divisor(-5) is None
    assert largest_divisor(-1) is None


def test_r1_fronteira_dois_e_tres():
    # Menores valores válidos logo acima do caso de erro
    assert largest_divisor(2) == 1
    assert largest_divisor(3) == 1
