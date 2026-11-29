import pytest
from alvo import has_close_elements


# R1 — Verifica se existem dois números na lista cuja distância é menor que o threshold.

def test_r1_exemplo_docstring_false():
    # Exemplo da docstring: nenhum par está a menos de 0.5 de distância.
    assert has_close_elements([1.0, 2.0, 3.0], 0.5) is False


def test_r1_exemplo_docstring_true():
    # Exemplo da docstring: 2.8 e 3.0 estão a 0.2 de distância (< 0.3).
    assert has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3) is True


def test_r1_par_mais_proximo_nao_adjacente_na_ordenacao_original():
    # Os dois números próximos (1.0 e 1.05) não são vizinhos imediatos na lista original.
    assert has_close_elements([1.0, 5.0, 9.0, 1.05], 0.1) is True


def test_r1_distancia_exatamente_igual_ao_threshold_nao_e_proxima():
    # Regra "mais próximos que o threshold" => distância == threshold não conta (fronteira).
    assert has_close_elements([1.0, 2.0], 1.0) is False


def test_r1_distancia_logo_abaixo_do_threshold_e_proxima():
    # Fronteira: distância um pouco menor que o threshold deve retornar True.
    assert has_close_elements([1.0, 2.0], 1.0 + 1e-9) is True


def test_r1_lista_vazia_nao_tem_pares():
    assert has_close_elements([], 0.5) is False


def test_r1_lista_com_um_elemento_nao_tem_pares():
    assert has_close_elements([3.14], 10.0) is False


def test_r1_numeros_iguais_sao_proximos_para_qualquer_threshold_positivo():
    # Dois valores idênticos têm distância 0, menor que qualquer threshold positivo.
    assert has_close_elements([2.5, 2.5], 0.01) is True


def test_r1_numeros_negativos():
    assert has_close_elements([-3.0, -1.0, -2.9], 0.2) is True


def test_r1_numeros_negativos_sem_proximos():
    assert has_close_elements([-10.0, -5.0, 0.0], 1.0) is False
