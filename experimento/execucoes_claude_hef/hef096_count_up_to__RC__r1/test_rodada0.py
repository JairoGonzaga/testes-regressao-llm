import pytest
from alvo import count_up_to


# ---------------------------------------------------------------------------
# R1 — Retorna a lista dos números primos estritamente menores que n
# ---------------------------------------------------------------------------

def test_r1_exemplo_n_5_retorna_2_3():
    # Exemplo da docstring: count_up_to(5) => [2,3]
    assert count_up_to(5) == [2, 3]


def test_r1_exemplo_n_11_retorna_primos_ate_7():
    # Exemplo da docstring: count_up_to(11) => [2,3,5,7]
    assert count_up_to(11) == [2, 3, 5, 7]


def test_r1_exemplo_n_0_retorna_lista_vazia():
    # Exemplo da docstring: count_up_to(0) => []
    assert count_up_to(0) == []


def test_r1_exemplo_n_20_retorna_primos_ate_19():
    # Exemplo da docstring: count_up_to(20) => [2,3,5,7,11,13,17,19]
    assert count_up_to(20) == [2, 3, 5, 7, 11, 13, 17, 19]


def test_r1_exemplo_n_1_retorna_lista_vazia():
    # Exemplo da docstring: count_up_to(1) => []
    assert count_up_to(1) == []


def test_r1_exemplo_n_18_retorna_primos_ate_17():
    # Exemplo da docstring: count_up_to(18) => [2,3,5,7,11,13,17]
    assert count_up_to(18) == [2, 3, 5, 7, 11, 13, 17]


# ---------------------------------------------------------------------------
# R1 — Valores-limite (fronteira do laço `range(2, n)` e do teste de primalidade)
# ---------------------------------------------------------------------------

def test_r1_limite_n_2_retorna_lista_vazia():
    # range(2, 2) é vazio: o número 2 não é estritamente menor que 2
    assert count_up_to(2) == []


def test_r1_limite_n_3_inclui_apenas_2():
    # 2 é o menor primo e é estritamente menor que 3
    assert count_up_to(3) == [2]


def test_r1_limite_n_4_inclui_2_e_3():
    # 3 é primo e estritamente menor que 4
    assert count_up_to(4) == [2, 3]


def test_r1_limite_n_5_exclui_o_proprio_n():
    # 5 é primo mas não é estritamente menor que 5
    assert count_up_to(5) == [2, 3]


def test_r1_limite_n_6_inclui_5():
    # 5 é primo e estritamente menor que 6
    assert count_up_to(6) == [2, 3, 5]


def test_r1_limite_n_7_exclui_7():
    # Fronteira de primo: 7 não entra quando n == 7
    assert count_up_to(7) == [2, 3, 5]


def test_r1_limite_n_8_inclui_7():
    assert count_up_to(8) == [2, 3, 5, 7]


def test_r1_limite_n_19_exclui_19():
    assert count_up_to(19) == [2, 3, 5, 7, 11, 13, 17]


def test_r1_limite_n_20_inclui_19():
    assert count_up_to(20) == [2, 3, 5, 7, 11, 13, 17, 19]


# ---------------------------------------------------------------------------
# R1 — Não-primos são excluídos (caminho em que `is_prime` vira False)
# ---------------------------------------------------------------------------

def test_r1_composto_4_e_excluido():
    # 4 = 2 * 2, divisível por 2
    assert 4 not in count_up_to(10)


def test_r1_composto_9_e_excluido():
    # 9 = 3 * 3, divisível por 3
    assert 9 not in count_up_to(12)


def test_r1_composto_15_e_excluido():
    # 15 = 3 * 5
    assert 15 not in count_up_to(20)


def test_r1_resultado_para_n_10_exclui_todos_os_compostos():
    assert count_up_to(10) == [2, 3, 5, 7]


def test_r1_quadrado_de_primo_e_excluido_para_n_26():
    # 25 = 5 * 5 é composto e deve ser excluído
    assert count_up_to(26) == [2, 3, 5, 7, 11, 13, 17, 19, 23]


# ---------------------------------------------------------------------------
# R1 — Caminho de laço: primos aparecem em ordem crescente e sem repetição
# ---------------------------------------------------------------------------

def test_r1_resultado_esta_em_ordem_crescente():
    resultado = count_up_to(50)
    assert resultado == sorted(resultado)


def test_r1_resultado_nao_contem_duplicatas():
    resultado = count_up_to(50)
    assert len(resultado) == len(set(resultado))


def test_r1_n_100_retorna_25_primos():
    resultado = count_up_to(100)
    assert len(resultado) == 25
    assert resultado[-1] == 97


def test_r1_n_grande_primeiro_e_ultimo_elemento():
    resultado = count_up_to(1000)
    assert resultado[0] == 2
    assert resultado[-1] == 997


# ---------------------------------------------------------------------------
# R1 — Tipo de retorno
# ---------------------------------------------------------------------------

def test_r1_retorno_e_do_tipo_lista():
    assert isinstance(count_up_to(10), list)


def test_r1_retorno_para_n_zero_e_lista_vazia_do_tipo_list():
    resultado = count_up_to(0)
    assert isinstance(resultado, list)
    assert resultado == []


# ---------------------------------------------------------------------------
# R1 — Entradas fora do domínio (negativos): o código atual retorna lista vazia
# ---------------------------------------------------------------------------

def test_r1_entrada_negativa_menos_1_retorna_lista_vazia():
    # range(2, -1) é vazio, logo o código devolve []
    assert count_up_to(-1) == []


def test_r1_entrada_negativa_menos_10_retorna_lista_vazia():
    assert count_up_to(-10) == []


# ---------------------------------------------------------------------------
# R1 — Comportamento com tipos não inteiros (fixa o comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_float_inteiro_5_0_gera_erro_de_range():
    # range não aceita float: o código atual levanta TypeError
    with pytest.raises(TypeError):
        count_up_to(5.0)


def test_r1_none_gera_erro():
    with pytest.raises(TypeError):
        count_up_to(None)


def test_r1_string_gera_erro():
    with pytest.raises(TypeError):
        count_up_to("10")
