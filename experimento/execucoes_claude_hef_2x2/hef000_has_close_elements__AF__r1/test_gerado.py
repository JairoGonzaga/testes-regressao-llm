import pytest
from alvo import has_close_elements


# R1 — Verifica se existem dois números na lista cuja distância é menor que o threshold.

def test_r1_exemplo_docstring_false():
    # Exemplo da docstring: nenhum par está a distância < 0.5
    assert has_close_elements([1.0, 2.0, 3.0], 0.5) is False


def test_r1_exemplo_docstring_true():
    # Exemplo da docstring: 2.8 e 3.0 estão a distância 0.2 < 0.3
    assert has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3) is True


def test_r1_par_proximo_retorna_true():
    assert has_close_elements([1.0, 1.1], 0.5) is True


def test_r1_par_distante_retorna_false():
    assert has_close_elements([1.0, 5.0], 0.5) is False


def test_r1_lista_com_dois_elementos_iguais_retorna_true():
    # Distância 0 é menor que qualquer threshold positivo
    assert has_close_elements([2.0, 2.0], 0.1) is True


def test_r1_elementos_proximos_fora_de_ordem_retorna_true():
    # O par próximo não está adjacente na lista original
    assert has_close_elements([1.0, 5.0, 1.2], 0.5) is True


def test_r1_nenhum_par_proximo_em_lista_maior_retorna_false():
    assert has_close_elements([1.0, 2.0, 3.0, 4.0, 5.0], 0.5) is False


# R1 — Fronteira: a comparação é estrita ("closer than"), logo distância igual ao threshold não conta.

def test_r1_fronteira_distancia_igual_ao_threshold_retorna_false():
    assert has_close_elements([1.0, 1.5], 0.5) is False


def test_r1_fronteira_distancia_logo_abaixo_do_threshold_retorna_true():
    assert has_close_elements([1.0, 1.49], 0.5) is True


def test_r1_fronteira_distancia_logo_acima_do_threshold_retorna_false():
    assert has_close_elements([1.0, 1.51], 0.5) is False


# R1 — Casos com lista vazia ou com um único elemento: não há par, portanto nenhum par está próximo.

def test_r1_lista_vazia_retorna_false():
    assert has_close_elements([], 0.5) is False


def test_r1_lista_com_um_elemento_retorna_false():
    assert has_close_elements([3.0], 0.5) is False


# R1 — Números negativos e decimais são tratados pela mesma distância absoluta.

def test_r1_numeros_negativos_proximos_retorna_true():
    assert has_close_elements([-1.0, -1.2], 0.5) is True


def test_r1_cruzando_zero_proximos_retorna_true():
    assert has_close_elements([-0.1, 0.1], 0.5) is True


def test_r1_cruzando_zero_distantes_retorna_false():
    assert has_close_elements([-1.0, 1.0], 0.5) is False
