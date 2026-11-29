import pytest
from alvo import count_up_to


# ---------------------------------------------------------------------------
# R1 — Retorna a lista dos números primos estritamente menores que n
# ---------------------------------------------------------------------------

def test_r1_exemplo_n_5_retorna_2_3():
    assert count_up_to(5) == [2, 3]


def test_r1_exemplo_n_11_retorna_primos_ate_7():
    assert count_up_to(11) == [2, 3, 5, 7]


def test_r1_exemplo_n_0_retorna_lista_vazia():
    assert count_up_to(0) == []


def test_r1_exemplo_n_20_retorna_primos_ate_19():
    assert count_up_to(20) == [2, 3, 5, 7, 11, 13, 17, 19]


def test_r1_exemplo_n_1_retorna_lista_vazia():
    assert count_up_to(1) == []


def test_r1_exemplo_n_18_retorna_primos_ate_17():
    assert count_up_to(18) == [2, 3, 5, 7, 11, 13, 17]


# ---------------------------------------------------------------------------
# R1 — Valores-limite do laço externo: range(2, n)
# ---------------------------------------------------------------------------

def test_r1_limite_n_negativo_retorna_lista_vazia():
    # range(2, -3) é vazio: o código não trata n negativo explicitamente
    assert count_up_to(-3) == []


def test_r1_limite_n_2_retorna_lista_vazia():
    # n é exclusivo: 2 não é menor que 2
    assert count_up_to(2) == []


def test_r1_limite_n_3_retorna_apenas_2():
    # 2 < 3 entra; 3 não entra
    assert count_up_to(3) == [2]


def test_r1_limite_n_4_inclui_3_mas_nao_4():
    assert count_up_to(4) == [2, 3]


def test_r1_limite_n_primo_exclui_proprio_n():
    # n = 7 é primo, mas não deve aparecer (estritamente menor)
    assert count_up_to(7) == [2, 3, 5]


def test_r1_limite_n_composto_logo_apos_primo():
    # n = 8: 7 entra (7 < 8)
    assert count_up_to(8) == [2, 3, 5, 7]


# ---------------------------------------------------------------------------
# R1 — Caminhos do laço interno (divisibilidade): range(2, i)
# ---------------------------------------------------------------------------

def test_r1_caminho_i_2_sem_divisores_no_laco_interno_eh_primo():
    # i = 2: range(2, 2) vazio -> is_prime permanece True
    assert count_up_to(3) == [2]


def test_r1_caminho_i_3_sem_divisor_eh_primo():
    # i = 3: j=2 não divide 3 -> primo
    assert count_up_to(4) == [2, 3]


def test_r1_caminho_composto_par_eh_rejeitado_no_primeiro_j():
    # i = 4: j=2 divide 4 -> break com is_prime False
    assert count_up_to(5) == [2, 3]


def test_r1_caminho_composto_quadrado_primo_eh_rejeitado():
    # i = 9: j=3 divide 9 -> rejeitado, mesmo com j ainda ímpar
    assert count_up_to(10) == [2, 3, 5, 7]


def test_r1_caminho_composto_multiplo_de_primo_grande_rejeitado():
    # i = 25: j=5 divide 25 -> rejeitado
    result = count_up_to(26)
    assert 25 not in result
    assert result == [2, 3, 5, 7, 11, 13, 17, 19, 23]


def test_r1_caminho_primo_sem_break_em_nenhum_j():
    # i = 97: nenhum j em [2, 97) divide 97 -> primo
    assert 97 in count_up_to(98)


def test_r1_caminho_composto_com_divisor_no_final_do_laco():
    # i = 49 = 7*7: divisor 7 é encontrado tardiamente no laço interno
    result = count_up_to(50)
    assert 49 not in result
    assert result[-1] == 47


# ---------------------------------------------------------------------------
# R1 — Retorno e tipo
# ---------------------------------------------------------------------------

def test_r1_retorno_eh_lista():
    assert isinstance(count_up_to(10), list)


def test_r1_retorno_e_lista_vazia_quando_nao_ha_primos():
    result = count_up_to(2)
    assert isinstance(result, list)
    assert result == []


def test_r1_retorno_ordem_crescente_sem_duplicatas():
    result = count_up_to(100)
    assert result == sorted(result)
    assert len(result) == len(set(result))


def test_r1_retorno_numeros_de_100_completo():
    assert count_up_to(100) == [
        2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
        53, 59, 61, 67, 71, 73, 79, 83, 89, 97,
    ]


def test_r1_retorno_e_nova_lista_a_cada_chamada():
    a = count_up_to(10)
    b = count_up_to(10)
    assert a == b
    assert a is not b


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / não inteiras (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_entrada_float_levanta_type_error():
    # range() não aceita float: comportamento atual é TypeError
    with pytest.raises(TypeError):
        count_up_to(5.0)


def test_r1_entrada_string_levanta_type_error():
    with pytest.raises(TypeError):
        count_up_to("10")


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        count_up_to(None)


def test_r1_entrada_bool_true_trata_como_1():
    # bool é subclasse de int: True == 1 -> range(2, True) vazio
    assert count_up_to(True) == []


def test_r1_entrada_bool_false_trata_como_0():
    assert count_up_to(False) == []
