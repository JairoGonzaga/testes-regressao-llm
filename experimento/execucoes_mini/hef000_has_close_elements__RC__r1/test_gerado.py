import pytest
from alvo import has_close_elements


# ---------------------------------------------------------------------------
# R1 - Detecção de pares de números mais próximos que o threshold
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_false():
    # Exemplo da docstring: nenhum par está a distância < 0.5
    assert has_close_elements([1.0, 2.0, 3.0], 0.5) is False


def test_r1_exemplo_docstring_true():
    # Exemplo da docstring: 2.8 e 3.0 estão a distância 0.2 < 0.3
    assert has_close_elements([1.0, 2.8, 3.0, 4.0, 5.0, 2.0], 0.3) is True


def test_r1_lista_vazia_retorna_false():
    # Laço externo não executa; cai no return False
    assert has_close_elements([], 0.5) is False


def test_r1_lista_com_um_elemento_retorna_false():
    # Só existe o par (i, i), que é ignorado pelo "idx != idx2"
    assert has_close_elements([1.0], 10.0) is False


def test_r1_lista_com_dois_elementos_proximos_true():
    assert has_close_elements([1.0, 1.1], 0.2) is True


def test_r1_lista_com_dois_elementos_distantes_false():
    assert has_close_elements([1.0, 5.0], 0.5) is False


# ---------------------------------------------------------------------------
# R1 - Valores-limite de "distance < threshold" (comparação estrita)
# ---------------------------------------------------------------------------

def test_r1_limite_distancia_igual_threshold_retorna_false():
    # distance == threshold: a comparação é estrita (<), logo False
    assert has_close_elements([1.0, 2.0], 1.0) is False


def test_r1_limite_distancia_logo_abaixo_threshold_retorna_true():
    # distance < threshold por um epsilon pequeno
    assert has_close_elements([1.0, 2.0], 1.0 + 1e-9) is True


def test_r1_limite_distancia_logo_acima_threshold_retorna_false():
    assert has_close_elements([1.0, 2.0], 1.0 - 1e-9) is False


def test_r1_threshold_zero_retorna_false():
    # Nenhuma distância é < 0, então nunca retorna True
    assert has_close_elements([1.0, 1.0], 0.0) is False


def test_r1_threshold_negativo_retorna_false():
    assert has_close_elements([1.0, 1.0], -1.0) is False


# ---------------------------------------------------------------------------
# R1 - Elementos duplicados e comportamento com índices
# ---------------------------------------------------------------------------

def test_r1_elementos_duplicados_retornam_true():
    # Valores iguais em índices diferentes: distância 0 < threshold positivo
    assert has_close_elements([3.0, 3.0], 0.1) is True


def test_r1_elementos_duplicados_threshold_zero_retorna_false():
    # distância 0 não é < 0
    assert has_close_elements([3.0, 3.0], 0.0) is False


def test_r1_par_proximo_no_fim_da_lista_retorna_true():
    assert has_close_elements([1.0, 5.0, 9.0, 9.05], 0.1) is True


def test_r1_par_proximo_no_inicio_da_lista_retorna_true():
    assert has_close_elements([1.0, 1.05, 9.0, 20.0], 0.1) is True


def test_r1_par_nao_adjacente_retorna_true():
    # Os elementos próximos não estão lado a lado
    assert has_close_elements([1.0, 10.0, 1.05], 0.1) is True


def test_r1_ordem_invertida_mesmo_resultado():
    # abs() torna a distância simétrica
    assert has_close_elements([2.0, 1.0], 1.5) is True
    assert has_close_elements([1.0, 2.0], 1.5) is True


# ---------------------------------------------------------------------------
# R1 - Números negativos, zeros e floats
# ---------------------------------------------------------------------------

def test_r1_numeros_negativos_true():
    assert has_close_elements([-5.0, -4.9, 10.0], 0.2) is True


def test_r1_numeros_negativos_false():
    assert has_close_elements([-5.0, -1.0, 3.0], 0.5) is False


def test_r1_cruzando_zero_true():
    assert has_close_elements([-0.05, 0.05], 0.2) is True


def test_r1_zeros_retornam_true():
    assert has_close_elements([0.0, 0.0, 1.0], 0.001) is True


def test_r1_floats_pequenos_true():
    assert has_close_elements([0.0001, 0.0002], 0.0002) is True


def test_r1_floats_grandes_false():
    assert has_close_elements([1e9, 2e9], 1e8) is False


def test_r1_inteiros_aceitos_como_entrada():
    # O código funciona com ints pois abs(a - b) funciona para ints
    assert has_close_elements([1, 2, 3], 1) is False
    assert has_close_elements([1, 2, 3], 2) is True


# ---------------------------------------------------------------------------
# R1 - Múltiplos pares; o primeiro encontrado já encerra a busca
# ---------------------------------------------------------------------------

def test_r1_multiplos_pares_proximos_retorna_true():
    assert has_close_elements([1.0, 1.01, 2.0, 2.01], 0.05) is True


def test_r1_um_par_proximo_entre_muitos_distantes_true():
    numbers = [10.0, 20.0, 30.0, 40.0, 50.0, 60.0, 60.5]
    assert has_close_elements(numbers, 1.0) is True


def test_r1_todos_distantes_entre_si_false():
    numbers = [10.0, 20.0, 30.0, 40.0, 50.0]
    assert has_close_elements(numbers, 9.99) is False


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas: comportamento atual (sem validação explícita)
# ---------------------------------------------------------------------------

def test_r1_entrada_nao_lista_levanta_typeerror():
    # Com None, enumerate(None) levanta TypeError
    with pytest.raises(TypeError):
        has_close_elements(None, 0.5)


def test_r1_threshold_none_levanta_typeerror():
    # Com threshold None, a comparação distance < None levanta TypeError
    with pytest.raises(TypeError):
        has_close_elements([1.0, 2.0], None)


def test_r1_elemento_nao_numerico_levanta_typeerror():
    # abs("a" - 1.0) levanta TypeError
    with pytest.raises(TypeError):
        has_close_elements(["a", 1.0], 0.5)


def test_r1_nan_nao_gera_proximidade_retorna_false():
    # Comparações com NaN são sempre False
    assert has_close_elements([float("nan"), 1.0], 10.0) is False


def test_r1_infinito_retorna_false():
    # inf - inf = nan; inf - 1.0 = inf; nenhuma distância < threshold finito
    assert has_close_elements([float("inf"), 1.0], 10.0) is False


def test_r1_inf_com_inf_retorna_false():
    # inf - inf = nan, comparação com NaN é False
    assert has_close_elements([float("inf"), float("inf")], 10.0) is False


def test_r1_tipo_de_retorno_e_bool():
    assert isinstance(has_close_elements([1.0, 2.0], 0.5), bool)
    assert isinstance(has_close_elements([1.0, 1.1], 0.5), bool)
