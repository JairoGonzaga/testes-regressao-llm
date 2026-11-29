import pytest
from alvo import has_close_elements


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_sem_pares_proximos():
    assert has_close_elements([1.0, 2.0, 3.0], 0.5) is False


def test_r1_docstring_exemplo_com_par_proximo():
    assert has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3) is True


# ---------------------------------------------------------------------------
# R1 - Caminho: lista vazia (laço externo nunca executa, retorna False)
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_false():
    assert has_close_elements([], 1.0) is False


# ---------------------------------------------------------------------------
# R1 - Caminho: lista com um único elemento (laço interno só vê idx == idx2)
# ---------------------------------------------------------------------------

def test_r1_um_elemento_retorna_false_mesmo_com_threshold_grande():
    assert has_close_elements([5.0], 100.0) is False


# ---------------------------------------------------------------------------
# R1 - Comparação `idx != idx2`: elemento não é comparado consigo mesmo
# ---------------------------------------------------------------------------

def test_r1_elemento_nao_compara_consigo_mesmo_mesmo_com_threshold_positivo():
    # distância de um elemento para si mesmo seria 0.0 < threshold,
    # mas o código ignora idx == idx2
    assert has_close_elements([2.0], 0.001) is False


def test_r1_valores_iguais_em_posicoes_diferentes_sao_proximos():
    # duas posições distintas com o mesmo valor: distância 0.0
    assert has_close_elements([2.0, 2.0], 0.1) is True


# ---------------------------------------------------------------------------
# R1 - Comparação `distance < threshold` (limite estrito)
# ---------------------------------------------------------------------------

def test_r1_distancia_igual_ao_threshold_nao_e_proxima():
    # |2.0 - 1.0| = 1.0, não é < 1.0
    assert has_close_elements([1.0, 2.0], 1.0) is False


def test_r1_distancia_logo_abaixo_do_threshold_e_proxima():
    # |2.0 - 1.0| = 1.0, é < 1.0000001
    assert has_close_elements([1.0, 2.0], 1.0000001) is True


def test_r1_distancia_logo_acima_do_threshold_nao_e_proxima():
    # |2.0 - 1.0| = 1.0, não é < 0.9999999
    assert has_close_elements([1.0, 2.0], 0.9999999) is False


# ---------------------------------------------------------------------------
# R1 - Uso de valor absoluto: ordem dos operandos não importa
# ---------------------------------------------------------------------------

def test_r1_ordem_crescente_e_decrescente_produzem_mesmo_resultado():
    assert has_close_elements([1.0, 1.2], 0.5) is True
    assert has_close_elements([1.2, 1.0], 0.5) is True


def test_r1_distancia_negativa_tratada_pelo_valor_absoluto():
    # elementos negativos: |-3.0 - (-2.5)| = 0.5
    assert has_close_elements([-3.0, -2.5], 0.6) is True
    assert has_close_elements([-3.0, -2.5], 0.5) is False


# ---------------------------------------------------------------------------
# R1 - Retorno False após esgotar o laço (nenhum par dentro do threshold)
# ---------------------------------------------------------------------------

def test_r1_todos_os_pares_distantes_retorna_false():
    assert has_close_elements([0.0, 10.0, 20.0, 30.0], 5.0) is False


# ---------------------------------------------------------------------------
# R1 - Retorno True logo ao encontrar o primeiro par (early return)
# ---------------------------------------------------------------------------

def test_r1_par_no_inicio_da_lista_retorna_true():
    assert has_close_elements([1.0, 1.1, 50.0, 100.0], 0.5) is True


def test_r1_par_no_fim_da_lista_retorna_true():
    assert has_close_elements([1.0, 50.0, 100.0, 100.05], 0.1) is True


def test_r1_par_nao_adjacente_e_detectado():
    # o par próximo está separado por elementos distantes
    assert has_close_elements([1.0, 9.0, 1.05], 0.1) is True


# ---------------------------------------------------------------------------
# R1 - Threshold zero e negativo (distance < threshold nunca satisfeito
#      para threshold <= 0, pois abs() >= 0)
# ---------------------------------------------------------------------------

def test_r1_threshold_zero_com_valores_iguais_retorna_false():
    # 0.0 < 0.0 é falso
    assert has_close_elements([3.0, 3.0], 0.0) is False


def test_r1_threshold_negativo_retorna_false():
    assert has_close_elements([3.0, 3.0], -1.0) is False
    assert has_close_elements([1.0, 1.1], -0.5) is False


# ---------------------------------------------------------------------------
# R1 - Tipos numéricos mistos (int e float)
# ---------------------------------------------------------------------------

def test_r1_aceita_inteiros_e_floats_misturados():
    assert has_close_elements([1, 2.5, 4], 1.0) is False
    assert has_close_elements([1, 2.5, 3], 0.6) is True


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas: comportamento atual para tipos não numéricos
# ---------------------------------------------------------------------------

def test_r1_lista_com_none_levanta_type_error():
    with pytest.raises(TypeError):
        has_close_elements([1.0, None], 0.5)


def test_r1_lista_com_string_levanta_type_error():
    with pytest.raises(TypeError):
        has_close_elements(["a", "b"], 0.5)


def test_r1_threshold_none_levanta_type_error_quando_ha_comparacao():
    with pytest.raises(TypeError):
        has_close_elements([1.0, 2.0], None)


def test_r1_threshold_none_com_lista_vazia_nao_levanta():
    # sem comparações, threshold nunca é usado
    assert has_close_elements([], None) is False


def test_r1_none_como_lista_levanta_type_error():
    with pytest.raises(TypeError):
        has_close_elements(None, 0.5)


# ---------------------------------------------------------------------------
# R1 - Valores especiais de ponto flutuante
# ---------------------------------------------------------------------------

def test_r1_nan_nunca_e_considerado_proximo():
    nan = float("nan")
    assert has_close_elements([nan, nan], 1.0) is False
    assert has_close_elements([1.0, nan], 1.0) is False


def test_r1_infinito_com_threshold_finito():
    inf = float("inf")
    assert has_close_elements([inf, inf], 1.0) is True  # inf - inf = nan, abs(nan) < 1.0 é False
