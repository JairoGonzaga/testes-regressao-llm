import pytest
from alvo import rolling_max


# ---------------------------------------------------------------------------
# R1 — Máximo acumulado (rolling maximum) até cada posição da sequência
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    # Exemplo literal da docstring original
    assert rolling_max([1, 2, 3, 2, 3, 4, 2]) == [1, 2, 3, 3, 3, 4, 4]


def test_r1_lista_vazia_retorna_lista_vazia():
    # Caminho do laço: zero iterações, retorno da lista inicial vazia
    assert rolling_max([]) == []


def test_r1_um_unico_elemento():
    # Caminho do ramo `running_max is None` executado uma única vez
    assert rolling_max([5]) == [5]


def test_r1_um_unico_elemento_zero():
    assert rolling_max([0]) == [0]


def test_r1_um_unico_elemento_negativo():
    assert rolling_max([-7]) == [-7]


def test_r1_sequencia_crescente():
    # Cada novo elemento substitui o máximo (ramo max(...) retorna o novo n)
    assert rolling_max([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_r1_sequencia_decrescente():
    # Máximo permanece no primeiro elemento (max(running_max, n) retorna running_max)
    assert rolling_max([5, 4, 3, 2, 1]) == [5, 5, 5, 5, 5]


def test_r1_todos_iguais():
    # Igualdade na comparação do max: valor permanece o mesmo
    assert rolling_max([3, 3, 3, 3]) == [3, 3, 3, 3]


def test_r1_primeiro_elemento_e_maximo_global():
    assert rolling_max([9, 1, 2, 3]) == [9, 9, 9, 9]


def test_r1_ultimo_elemento_e_maximo_global():
    assert rolling_max([1, 2, 3, 9]) == [1, 2, 3, 9]


def test_r1_maximo_no_meio():
    assert rolling_max([1, 8, 3, 2]) == [1, 8, 8, 8]


def test_r1_valores_negativos():
    assert rolling_max([-5, -3, -4, -1, -2]) == [-5, -3, -3, -1, -1]


def test_r1_zeros_e_negativos_misturados():
    assert rolling_max([0, -1, 0, -2, 1]) == [0, 0, 0, 0, 1]


def test_r1_limite_inferior_negativo_com_zero():
    # Fronteira entre negativo e zero
    assert rolling_max([-1, 0]) == [-1, 0]
    assert rolling_max([0, -1]) == [0, 0]


def test_r1_valores_grandes():
    grande = 10**18
    assert rolling_max([grande, grande + 1, grande - 1]) == [grande, grande + 1, grande + 1]


def test_r1_valores_iguais_ao_limite_entre_inicio_e_resto():
    # Segundo elemento igual ao primeiro (fronteira da comparação)
    assert rolling_max([4, 4, 5, 5, 4]) == [4, 4, 5, 5, 5]


def test_r1_nao_modifica_lista_original():
    entrada = [1, 2, 3, 2]
    copia = list(entrada)
    rolling_max(entrada)
    assert entrada == copia


def test_r1_retorna_nova_lista():
    entrada = [1, 2, 3]
    resultado = rolling_max(entrada)
    assert resultado is not entrada
    assert isinstance(resultado, list)


def test_r1_tamanho_do_resultado_igual_ao_da_entrada():
    entrada = [4, 1, 7, 2, 9, 0]
    assert len(rolling_max(entrada)) == len(entrada)


def test_r1_resultado_nunca_decresce():
    entrada = [3, 1, 4, 1, 5, 9, 2, 6]
    resultado = rolling_max(entrada)
    assert all(resultado[i] <= resultado[i + 1] for i in range(len(resultado) - 1))


def test_r1_ultimo_valor_do_resultado_e_maximo_da_entrada():
    entrada = [3, 1, 4, 1, 5, 9, 2, 6]
    assert rolling_max(entrada)[-1] == max(entrada)


# ---------------------------------------------------------------------------
# R1 (entradas inválidas) — comportamento atual sem validação explícita
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    # Iterar sobre None lança TypeError
    with pytest.raises(TypeError):
        rolling_max(None)


def test_r1_entrada_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        rolling_max(42)


def test_r1_elemento_nao_comparavel_levanta_type_error():
    # max entre int e str lança TypeError
    with pytest.raises(TypeError):
        rolling_max([1, "2", 3])
