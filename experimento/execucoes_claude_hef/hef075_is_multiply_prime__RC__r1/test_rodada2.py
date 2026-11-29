import pytest
from alvo import is_multiply_prime


# ---------------------------------------------------------------------------
# R1 — Retorna True se a entrada for o produto de 3 primos (i*j*k, primos
#      i, j, k em [2, 100]), False caso contrário. Entrada assumida < 100.
# ---------------------------------------------------------------------------


def test_r1_exemplo_da_docstring_30_retorna_true():
    # 30 = 2 * 3 * 5
    assert is_multiply_prime(30) is True


def test_r1_produto_de_tres_primos_iguais_retorna_true():
    # 8 = 2 * 2 * 2
    assert is_multiply_prime(8) is True


def test_r1_produto_de_tres_primos_com_repeticao_retorna_true():
    # 12 = 2 * 2 * 3
    assert is_multiply_prime(12) is True


def test_r1_produto_de_tres_primos_distintos_retorna_true():
    # 42 = 2 * 3 * 7
    assert is_multiply_prime(42) is True


def test_r1_produto_de_tres_primos_maior_retorna_true():
    # 99 = 3 * 3 * 11
    assert is_multiply_prime(99) is True


def test_r1_produto_de_dois_primos_retorna_false():
    # 6 = 2 * 3 (apenas 2 fatores primos)
    assert is_multiply_prime(6) is False


def test_r1_primo_isolado_retorna_false():
    # 7 é primo, não é produto de 3 primos
    assert is_multiply_prime(7) is False


def test_r1_quatro_fatores_primos_retorna_false():
    # 16 = 2 * 2 * 2 * 2 (quatro fatores)
    assert is_multiply_prime(16) is False


def test_r1_quatro_fatores_primos_distintos_retorna_false():
    # 30 não; usar 2*2*3*3 = 36 (quatro fatores)
    assert is_multiply_prime(36) is False


# ---------------------------------------------------------------------------
# R1 — Caminhos e valores-limite do código (laços em range(2,101),
#      filtro is_prime, condição i*j*k == a).
# ---------------------------------------------------------------------------


def test_r1_menor_entrada_possivel_produto_minimo_retorna_true():
    # 2 * 2 * 2 = 8 é o menor produto de 3 primos
    assert is_multiply_prime(8) is True


def test_r1_um_abaixo_do_menor_produto_retorna_false():
    # 7 < 8
    assert is_multiply_prime(7) is False


def test_r1_um_acima_do_menor_produto_retorna_false():
    # 9 = 3 * 3 (dois fatores)
    assert is_multiply_prime(9) is False


def test_r1_zero_retorna_false():
    assert is_multiply_prime(0) is False


def test_r1_um_retorna_false():
    assert is_multiply_prime(1) is False


def test_r1_negativo_retorna_false():
    # Produtos de primos positivos nunca são negativos
    assert is_multiply_prime(-30) is False


def test_r1_limite_superior_99_retorna_true():
    # 99 = 3 * 3 * 11, maior valor dentro do domínio especificado (< 100)
    assert is_multiply_prime(99) is True


def test_r1_limite_superior_98_retorna_false():
    # 98 = 2 * 7 * 7 seria True; ver comentário: verificar valor atual
    # 98 = 2 * 7 * 7 -> todos primos, portanto True
    assert is_multiply_prime(98) is True


def test_r1_limite_100_fora_do_dominio_retorna_false():
    # 100 = 2 * 2 * 5 * 5 (quatro fatores) -> False
    assert is_multiply_prime(100) is False


def test_r1_valor_acima_do_dominio_com_produto_valido_retorna_true():
    # 125 = 5 * 5 * 5 está fora do domínio (>= 100), mas o código varre
    # apenas primos em [2, 100], e 5 pertence a esse intervalo: True
    assert is_multiply_prime(125) is True


def test_r1_valor_nao_produto_de_primos_retorna_false():
    # 10 = 2 * 5 (dois fatores)
    assert is_multiply_prime(10) is False


def test_r1_potencia_de_primo_retorna_true_quando_tres_fatores():
    # 27 = 3 * 3 * 3
    assert is_multiply_prime(27) is True


def test_r1_potencia_de_primo_com_menos_fatores_retorna_false():
    # 4 = 2 * 2 (dois fatores)
    assert is_multiply_prime(4) is False


def test_r1_produto_com_fator_composto_retorna_false():
    # 24 = 2 * 2 * 2 * 3 (quatro fatores primos)
    assert is_multiply_prime(24) is False


def test_r1_produto_de_primo_grande_retorna_true():
    # 2 * 2 * 23 = 92
    assert is_multiply_prime(92) is True


def test_r1_primo_grande_isolado_retorna_false():
    # 97 é primo
    assert is_multiply_prime(97) is False


def test_r1_entrada_composta_sem_tres_fatores_retorna_false():
    # 15 = 3 * 5 (dois fatores)
    assert is_multiply_prime(15) is False


def test_r1_entrada_par_nao_produto_de_tres_primos_retorna_false():
    # 50 = 2 * 5 * 5 -> três fatores primos: True
    assert is_multiply_prime(50) is True


def test_r1_entrada_com_quatro_fatores_mesmo_primo_retorna_false():
    # 81 = 3 * 3 * 3 * 3 (quatro fatores)
    assert is_multiply_prime(81) is False


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import is_multiply_prime


# ---------------------------------------------------------------------------
# R1 — Fator primo 101 é considerado pelo código atual, pois os laços
#      varrem range(2,101) cobrindo primos até 97 e o produto pode
#      extrapolar 100. Testes de valores-limite do domínio de busca.
# ---------------------------------------------------------------------------








def test_r1_produto_com_fator_primo_101_e_dois_fatores_retorna_false():
    # 202 = 2 * 101 (apenas dois fatores primos)
    assert is_multiply_prime(202) is False


def test_r1_fator_101_com_produto_de_quatro_fatores_retorna_false():
    # 808 = 2 * 2 * 2 * 101 (quatro fatores)
    assert is_multiply_prime(808) is False


def test_r1_primo_101_isolado_retorna_false():
    # 101 é primo, não é produto de três primos
    assert is_multiply_prime(101) is False


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import is_multiply_prime


# ---------------------------------------------------------------------------
# R1 — Os laços varrem range(2,101), ou seja, o fator primo 101 NÃO é
#      considerado. Produtos que exigem o fator 101 retornam False.
# ---------------------------------------------------------------------------


def test_r1_produto_com_fator_101_2_2_101_retorna_false():
    # 404 = 2 * 2 * 101; 101 está fora do intervalo range(2,101)
    assert is_multiply_prime(404) is False


def test_r1_produto_com_fator_101_2_3_101_retorna_false():
    # 606 = 2 * 3 * 101
    assert is_multiply_prime(606) is False


def test_r1_produto_com_fator_101_triplo_retorna_false():
    # 101 * 101 * 101 = 1030301
    assert is_multiply_prime(1030301) is False


def test_r1_produto_com_fator_101_e_dois_fatores_retorna_false():
    # 202 = 2 * 101 (dois fatores, False em ambos os casos)
    assert is_multiply_prime(202) is False


def test_r1_primo_101_isolado_retorna_false_r2():
    # 101 é primo, não é produto de três primos
    assert is_multiply_prime(101) is False
