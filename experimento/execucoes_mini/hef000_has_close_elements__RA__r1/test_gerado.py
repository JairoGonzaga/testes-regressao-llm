import pytest
from alvo import has_close_elements


# ---------------------------------------------------------------------------
# R1 — Verifica se existe algum par de números cuja distância absoluta é
# estritamente menor que o threshold.
# ---------------------------------------------------------------------------


def test_r1_exemplo_docstring_retorna_false():
    # Exemplo da docstring: nenhum par está a menos de 0.5 de distância
    assert has_close_elements([1.0, 2.0, 3.0], 0.5) is False


def test_r1_exemplo_docstring_retorna_true():
    # Exemplo da docstring: (2.8, 3.0) e (2.0, ...) estão a menos de 0.3
    assert has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3) is True


def test_r1_lista_vazia_retorna_false():
    # Sem elementos não há par algum
    assert has_close_elements([], 1.0) is False


def test_r1_lista_com_um_elemento_retorna_false():
    # Um único elemento não forma par consigo mesmo (idx != idx2)
    assert has_close_elements([5.0], 10.0) is False


def test_r1_dois_elementos_dentro_do_threshold_retorna_true():
    assert has_close_elements([1.0, 1.4], 0.5) is True


def test_r1_dois_elementos_fora_do_threshold_retorna_false():
    assert has_close_elements([1.0, 2.0], 0.5) is False


# ---------------------------------------------------------------------------
# R1 — Valores-limite da comparação estrita `distance < threshold`.
# ---------------------------------------------------------------------------


def test_r1_distancia_igual_ao_threshold_retorna_false():
    # Comparação é estrita: distância == threshold NÃO conta como "próximo"
    assert has_close_elements([1.0, 2.0], 1.0) is False


def test_r1_distancia_um_pouco_menor_que_threshold_retorna_true():
    assert has_close_elements([1.0, 1.9], 1.0) is True


def test_r1_distancia_um_pouco_maior_que_threshold_retorna_false():
    assert has_close_elements([1.0, 2.1], 1.0) is False


def test_r1_threshold_zero_retorna_false_mesmo_com_elementos_iguais():
    # distance (0.0) < 0.0 é falso
    assert has_close_elements([1.0, 1.0], 0.0) is False


def test_r1_threshold_zero_com_elementos_distintos_retorna_false():
    assert has_close_elements([1.0, 2.0, 3.0], 0.0) is False


def test_r1_threshold_negativo_retorna_false():
    # abs(...) >= 0 nunca é < threshold negativo
    assert has_close_elements([1.0, 1.0], -1.0) is False


def test_r1_threshold_muito_grande_retorna_true_com_dois_elementos():
    assert has_close_elements([0.0, 1e9], 1e10) is True


# ---------------------------------------------------------------------------
# R1 — Simetria e uso de valor absoluto (ordem dos elementos não importa).
# ---------------------------------------------------------------------------


def test_r1_ordem_decrescente_tambem_detecta_par():
    assert has_close_elements([3.0, 2.8, 1.0], 0.3) is True


def test_r1_distancia_usa_valor_absoluto_com_negativos():
    # -1.0 e -1.2 estão a 0.2 de distância
    assert has_close_elements([-1.0, -1.2], 0.3) is True


def test_r1_par_negativo_e_positivo_longe_retorna_false():
    assert has_close_elements([-5.0, 5.0], 1.0) is False


def test_r1_par_negativo_e_positivo_perto_de_zero_retorna_true():
    assert has_close_elements([-0.1, 0.1], 0.5) is True


# ---------------------------------------------------------------------------
# R1 — Par encontrado em posições diferentes da lista (laço externo/interno).
# ---------------------------------------------------------------------------


def test_r1_par_no_inicio_da_lista_retorna_true():
    assert has_close_elements([1.0, 1.1, 10.0, 20.0], 0.5) is True


def test_r1_par_no_fim_da_lista_retorna_true():
    assert has_close_elements([10.0, 20.0, 30.0, 30.1], 0.5) is True


def test_r1_par_no_meio_da_lista_retorna_true():
    assert has_close_elements([1.0, 10.0, 10.2, 50.0], 0.5) is True


def test_r1_nenhum_par_em_lista_longa_retorna_false():
    assert has_close_elements([0.0, 2.0, 4.0, 6.0, 8.0], 1.5) is False


# ---------------------------------------------------------------------------
# R1 — Elementos duplicados: a comparação ocorre entre índices distintos,
# portanto valores iguais em posições diferentes contam como par.
# ---------------------------------------------------------------------------


def test_r1_valores_duplicados_retornam_true_mesmo_com_threshold_pequeno():
    assert has_close_elements([2.0, 2.0], 0.001) is True


def test_r1_valor_duplicado_com_threshold_zero_retorna_false():
    assert has_close_elements([2.0, 2.0, 2.0], 0.0) is False


# ---------------------------------------------------------------------------
# R1 — Números de ponto flutuante e casos extremos.
# ---------------------------------------------------------------------------


def test_r1_inteiros_sao_aceitos_como_entrada():
    assert has_close_elements([1, 2, 3], 1) is False
    assert has_close_elements([1, 2, 3], 2) is True


def test_r1_floats_muito_proximos_retornam_true():
    assert has_close_elements([0.1, 0.1 + 1e-9], 1e-6) is True


def test_r1_retorno_e_sempre_bool():
    assert isinstance(has_close_elements([1.0, 2.0], 0.5), bool)
    assert isinstance(has_close_elements([1.0, 1.1], 0.5), bool)


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas: o código atual não faz validação explícita.
# Estes testes fixam o comportamento observado (tipos não numéricos levantam
# TypeError ao calcular abs(a - b)).
# ---------------------------------------------------------------------------


def test_r1_entrada_com_string_levanta_type_error():
    with pytest.raises(TypeError):
        has_close_elements(["a", "b"], 0.5)


def test_r1_entrada_com_none_na_lista_levanta_type_error():
    with pytest.raises(TypeError):
        has_close_elements([1.0, None], 0.5)


def test_r1_threshold_none_com_dois_elementos_levanta_type_error():
    # Comparação `distance < None` levanta TypeError
    with pytest.raises(TypeError):
        has_close_elements([1.0, 2.0], None)


def test_r1_numbers_none_levanta_type_error():
    with pytest.raises(TypeError):
        has_close_elements(None, 0.5)
