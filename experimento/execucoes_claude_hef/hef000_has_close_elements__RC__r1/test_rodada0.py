import pytest
from alvo import has_close_elements


# R1 — Verifica se existe algum par de números com distância estritamente menor que o threshold.


def test_r1_exemplo_docstring_false():
    # Exemplo da docstring: nenhum par está a menos de 0.5
    assert has_close_elements([1.0, 2.0, 3.0], 0.5) is False


def test_r1_exemplo_docstring_true():
    # Exemplo da docstring: 2.8 e 3.0 (distância 0.2) < 0.3
    assert has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3) is True


def test_r1_lista_vazia_retorna_false():
    # Sem elementos não há par; o laço externo nem executa
    assert has_close_elements([], 0.5) is False


def test_r1_lista_com_um_elemento_retorna_false():
    # Um único elemento não forma par (idx != idx2 nunca é verdadeiro)
    assert has_close_elements([1.0], 0.5) is False


def test_r1_lista_com_um_elemento_threshold_zero_retorna_false():
    assert has_close_elements([1.0], 0.0) is False


def test_r1_lista_com_um_elemento_threshold_grande_retorna_false():
    assert has_close_elements([1.0], 1000.0) is False


def test_r1_dois_elementos_distancia_menor_que_threshold_true():
    # distância 0.5 < threshold 1.0
    assert has_close_elements([1.0, 1.5], 1.0) is True


def test_r1_dois_elementos_distancia_igual_threshold_false():
    # Limite: distância 0.5 == threshold 0.5 -> comparação estrita (<) resulta em False
    assert has_close_elements([1.0, 1.5], 0.5) is False


def test_r1_dois_elementos_distancia_maior_que_threshold_false():
    assert has_close_elements([1.0, 2.0], 0.5) is False


def test_r1_limite_logo_abaixo_do_threshold_true():
    # distância 0.4999 < 0.5
    assert has_close_elements([1.0, 1.4999], 0.5) is True


def test_r1_limite_logo_acima_do_threshold_false():
    # distância 0.5001 > 0.5
    assert has_close_elements([1.0, 1.5001], 0.5) is False


def test_r1_threshold_zero_nunca_true_para_valores_distintos():
    # abs(...) < 0 nunca é verdadeiro
    assert has_close_elements([1.0, 2.0, 3.0], 0.0) is False


def test_r1_threshold_zero_com_valores_repetidos_false():
    # Mesmo valor (distância 0) não é < 0.0
    assert has_close_elements([1.0, 1.0], 0.0) is False


def test_r1_valores_repetidos_com_threshold_positivo_true():
    # Duplicatas têm distância 0, que é < qualquer threshold positivo
    assert has_close_elements([2.0, 2.0], 0.1) is True


def test_r1_valores_repetidos_no_meio_da_lista_true():
    assert has_close_elements([1.0, 5.0, 9.0, 5.0], 0.1) is True


def test_r1_par_nao_adjacente_true():
    # O par próximo está na primeira e última posição
    assert has_close_elements([1.0, 10.0, 20.0, 1.05], 0.1) is True


def test_r1_par_no_fim_da_lista_true():
    assert has_close_elements([1.0, 5.0, 10.0, 10.05], 0.1) is True


def test_r1_par_no_inicio_da_lista_true():
    assert has_close_elements([1.0, 1.05, 10.0, 20.0], 0.1) is True


def test_r1_ordem_decrescente_true():
    # abs() torna a verificação independente da ordem
    assert has_close_elements([3.0, 2.8, 1.0], 0.3) is True


def test_r1_ordem_decrescente_false():
    assert has_close_elements([5.0, 3.0, 1.0], 0.5) is False


def test_r1_numeros_negativos_true():
    assert has_close_elements([-1.0, -1.1, -5.0], 0.2) is True


def test_r1_numeros_negativos_e_positivos_cruzando_zero_true():
    # -0.05 e 0.05 têm distância 0.1 < 0.2
    assert has_close_elements([-0.05, 0.05, 10.0], 0.2) is True


def test_r1_numeros_negativos_e_positivos_cruzando_zero_false():
    assert has_close_elements([-1.0, 1.0], 0.5) is False


def test_r1_floats_muito_pequenos_true():
    assert has_close_elements([0.0, 1e-9], 1e-8) is True


def test_r1_floats_muito_grandes_false():
    assert has_close_elements([1e12, 2e12], 1e11) is False


def test_r1_floats_muito_grandes_true():
    assert has_close_elements([1e12, 1e12 + 1.0], 2.0) is True


def test_r1_threshold_negativo_retorna_false():
    # abs(...) >= 0 nunca é < threshold negativo
    assert has_close_elements([1.0, 1.0], -1.0) is False


def test_r1_threshold_negativo_com_valores_distintos_false():
    assert has_close_elements([1.0, 2.0], -0.5) is False


def test_r1_lista_grande_sem_pares_proximos_false():
    numbers = [float(i * 10) for i in range(100)]
    assert has_close_elements(numbers, 5.0) is False


def test_r1_lista_grande_com_par_proximo_no_fim_true():
    numbers = [float(i * 10) for i in range(100)]
    numbers.append(numbers[-1] + 0.5)
    assert has_close_elements(numbers, 1.0) is True


def test_r1_retorno_e_booleano_estrito_true():
    result = has_close_elements([1.0, 1.1], 0.5)
    assert isinstance(result, bool)
    assert result is True


def test_r1_retorno_e_booleano_estrito_false():
    result = has_close_elements([1.0, 9.0], 0.5)
    assert isinstance(result, bool)
    assert result is False




def test_r1_lista_com_tres_elementos_todos_distantes_false():
    assert has_close_elements([1.0, 4.0, 7.0], 2.5) is False


def test_r1_lista_com_tres_elementos_dois_proximos_true():
    assert has_close_elements([1.0, 4.0, 4.5], 1.0) is True


def test_r1_lista_nao_e_modificada():
    numbers = [3.0, 1.0, 2.0]
    original = list(numbers)
    has_close_elements(numbers, 0.5)
    assert numbers == original
