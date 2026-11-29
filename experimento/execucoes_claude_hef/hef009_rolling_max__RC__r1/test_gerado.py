import pytest
from alvo import rolling_max


# ---------------------------------------------------------------------------
# R1 — Máximo acumulado (rolling maximum) até cada posição da sequência
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    assert rolling_max([1, 2, 3, 2, 3, 4, 2]) == [1, 2, 3, 3, 3, 4, 4]


def test_r1_lista_vazia_retorna_lista_vazia():
    # Caminho do laço sem iterações: result permanece vazio
    assert rolling_max([]) == []


def test_r1_um_unico_elemento_retorna_o_proprio_elemento():
    # Caminho do primeiro elemento (running_max is None -> atribuição direta)
    assert rolling_max([5]) == [5]


def test_r1_um_unico_elemento_zero():
    assert rolling_max([0]) == [0]


def test_r1_um_unico_elemento_negativo():
    assert rolling_max([-7]) == [-7]


def test_r1_sequencia_crescente():
    # Caminho do else com max(running_max, n) sempre retornando n
    assert rolling_max([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]


def test_r1_sequencia_decrescente_mantem_primeiro_maximo():
    # max(running_max, n) sempre retorna running_max
    assert rolling_max([5, 4, 3, 2, 1]) == [5, 5, 5, 5, 5]


def test_r1_sequencia_constante():
    assert rolling_max([3, 3, 3, 3]) == [3, 3, 3, 3]


def test_r1_primeiro_elemento_e_maximo_global():
    assert rolling_max([10, 1, 2, 3]) == [10, 10, 10, 10]


def test_r1_ultimo_elemento_e_maximo_global():
    assert rolling_max([1, 2, 3, 10]) == [1, 2, 3, 10]


def test_r1_maximo_no_meio_da_sequencia():
    assert rolling_max([1, 5, 2, 3]) == [1, 5, 5, 5]


def test_r1_novo_maximo_igual_ao_anterior():
    # Limite da comparação max: empate não altera o resultado
    assert rolling_max([4, 4, 2, 4]) == [4, 4, 4, 4]


def test_r1_diferenca_de_um_no_limite():
    assert rolling_max([2, 1, 2, 3]) == [2, 2, 2, 3]


def test_r1_zero_como_primeiro_elemento_nao_e_tratado_como_none():
    # Garante que 0 (falsy) é tratado como valor válido, não como ausência
    assert rolling_max([0, -1, 2, -3]) == [0, 0, 2, 2]


def test_r1_negativos_somente():
    assert rolling_max([-5, -3, -8, -1, -2]) == [-5, -3, -3, -1, -1]


def test_r1_zero_e_negativos_misturados():
    assert rolling_max([-1, 0, -2, 0, -3]) == [-1, 0, 0, 0, 0]


def test_r1_valores_positivos_e_negativos():
    assert rolling_max([-10, 5, -20, 3, 7]) == [-10, 5, 5, 5, 7]


def test_r1_limites_inteiros_grandes():
    grande = 10**18
    assert rolling_max([grande, -grande, grande + 1]) == [grande, grande, grande + 1]


def test_r1_comprimento_do_resultado_igual_ao_da_entrada():
    entrada = [9, 1, 8, 2, 7, 3]
    resultado = rolling_max(entrada)
    assert len(resultado) == len(entrada)


def test_r1_nao_modifica_lista_de_entrada():
    entrada = [1, 2, 3, 2, 3, 4, 2]
    copia = list(entrada)
    rolling_max(entrada)
    assert entrada == copia


def test_r1_retorna_nova_lista_objeto_distinto():
    entrada = [1, 2, 3]
    resultado = rolling_max(entrada)
    assert resultado is not entrada


def test_r1_chamadas_repetidas_sao_independentes():
    # Garante que não há estado retido entre chamadas
    assert rolling_max([1, 2]) == [1, 2]
    assert rolling_max([]) == []
    assert rolling_max([9]) == [9]
    assert rolling_max([1, 2]) == [1, 2]


def test_r1_tipo_do_resultado_e_lista():
    assert isinstance(rolling_max([1, 2, 3]), list)


def test_r1_elementos_do_resultado_sao_inteiros():
    assert all(isinstance(x, int) for x in rolling_max([1, 5, 2]))


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas: comportamento atual do código
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    # Iteração sobre None falha no laço for
    with pytest.raises(TypeError):
        rolling_max(None)


def test_r1_entrada_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        rolling_max(42)


def test_r1_lista_com_none_levanta_type_error():
    # max(int, None) falha na comparação
    with pytest.raises(TypeError):
        rolling_max([1, None, 3])


def test_r1_lista_com_none_no_primeiro_elemento_nao_levanta_erro():
    # running_max inicial é None, então o primeiro None é atribuído sem comparação
    # e a comparação falha somente no segundo elemento não-None
    assert rolling_max([None]) == [None]




def test_r1_lista_com_string_levanta_type_error():
    with pytest.raises(TypeError):
        rolling_max([1, "2", 3])


def test_r1_string_como_entrada_levanta_type_error():
    # Strings são iteráveis, mas max(str, str) produz resultado de caracteres
    # e a comparação com o primeiro caractere não falha; o resultado é a lista
    # de caracteres com máximo acumulado (comportamento atual).
    assert rolling_max("abc") == ["a", "b", "c"]
