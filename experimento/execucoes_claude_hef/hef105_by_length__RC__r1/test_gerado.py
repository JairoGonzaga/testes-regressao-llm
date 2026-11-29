import pytest

from alvo import by_length


# ---------------------------------------------------------------------------
# R1 - Exemplo principal da docstring: ordenar, inverter e mapear dígitos 1-9
# ---------------------------------------------------------------------------

def test_r1_exemplo_principal_da_docstring():
    arr = [2, 1, 1, 4, 5, 8, 2, 3]
    assert by_length(arr) == ["Eight", "Five", "Four", "Three", "Two", "Two", "One", "One"]


def test_r1_exemplo_com_numero_estranho_ignorado():
    arr = [1, -1, 55]
    assert by_length(arr) == ["One"]


def test_r1_mapeia_todos_os_digitos_de_1_a_9():
    arr = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    assert by_length(arr) == [
        "Nine", "Eight", "Seven", "Six", "Five", "Four", "Three", "Two", "One",
    ]


def test_r1_ordena_em_ordem_decrescente_antes_de_mapear():
    arr = [1, 9]
    assert by_length(arr) == ["Nine", "One"]


def test_r1_valores_repetidos_sao_mantidos():
    arr = [5, 5, 5]
    assert by_length(arr) == ["Five", "Five", "Five"]


def test_r1_ordenacao_independe_da_ordem_de_entrada():
    assert by_length([3, 1, 2]) == by_length([1, 2, 3]) == ["Three", "Two", "One"]


# ---------------------------------------------------------------------------
# R2 - Lista vazia retorna lista vazia
# ---------------------------------------------------------------------------

def test_r2_lista_vazia_retorna_lista_vazia():
    assert by_length([]) == []


def test_r2_retorno_e_do_tipo_list_para_lista_vazia():
    assert isinstance(by_length([]), list)


# ---------------------------------------------------------------------------
# R3 - Valores fora do intervalo 1..9 são ignorados
# ---------------------------------------------------------------------------

def test_r3_zero_e_ignorado():
    assert by_length([0]) == []


def test_r3_valor_limite_inferior_menos_um_e_ignorado():
    assert by_length([-1]) == []


def test_r3_valor_limite_superior_dez_e_ignorado():
    assert by_length([10]) == []


def test_r3_limite_inferior_um_e_aceito():
    assert by_length([1]) == ["One"]


def test_r3_limite_superior_nove_e_aceito():
    assert by_length([9]) == ["Nine"]


def test_r3_numeros_grandes_sao_ignorados():
    assert by_length([55, 100, 1000]) == []


def test_r3_numeros_negativos_sao_ignorados():
    assert by_length([-5, -9, -100]) == []


def test_r3_somente_valores_invalidos_retorna_lista_vazia():
    assert by_length([0, -1, 10, 55]) == []


def test_r3_mistura_validos_e_invalidos_mantem_apenas_validos():
    arr = [0, 3, 10, -2, 7, 1, 99]
    assert by_length(arr) == ["Seven", "Three", "One"]


# ---------------------------------------------------------------------------
# R4 - Entradas não inteiras que não são chaves do dicionário são ignoradas
# ---------------------------------------------------------------------------

def test_r4_float_sem_correspondencia_no_dicionario_e_ignorado():
    assert by_length([2.5]) == []


def test_r4_float_inteiro_equivalente_e_mapeado_pela_chave_hash():
    # 2.0 == 2 e hash(2.0) == hash(2): o dicionário o encontra
    assert by_length([2.0]) == ["Two"]


def test_r4_string_nao_e_mapeada():
    # strings não são chaves do dicionário; a exceção é capturada e ignorada
    assert by_length(["1"]) == []


def test_r4_none_e_ignorado():
    assert by_length([None]) == []


def test_r4_booleano_true_e_mapeado_como_um():
    # True == 1 e hash(True) == hash(1)
    assert by_length([True]) == ["One"]


def test_r4_booleano_false_e_ignorado():
    # False == 0, fora do intervalo
    assert by_length([False]) == []


# ---------------------------------------------------------------------------
# R5 - Entrada não ordenável gera exceção (comportamento atual)
# ---------------------------------------------------------------------------

def test_r5_lista_com_tipos_misturados_nao_ordenaveis_levanta_typeerror():
    with pytest.raises(TypeError):
        by_length([1, "a"])


def test_r5_argumento_nao_iteravel_levanta_typeerror():
    with pytest.raises(TypeError):
        by_length(5)


def test_r5_none_como_argumento_levanta_typeerror():
    with pytest.raises(TypeError):
        by_length(None)


# ---------------------------------------------------------------------------
# R6 - Aceita outros iteráveis e não modifica a entrada original
# ---------------------------------------------------------------------------

def test_r6_aceita_tupla_como_entrada():
    assert by_length((2, 1)) == ["Two", "One"]


def test_r6_aceita_range_como_entrada():
    assert by_length(range(1, 4)) == ["Three", "Two", "One"]


def test_r6_nao_modifica_lista_original():
    arr = [2, 1, 1, 4, 5, 8, 2, 3]
    copia = list(arr)
    by_length(arr)
    assert arr == copia


def test_r6_retorna_nova_lista_e_nao_a_mesma_instancia():
    arr = [1, 2]
    resultado = by_length(arr)
    assert resultado is not arr
EOF
