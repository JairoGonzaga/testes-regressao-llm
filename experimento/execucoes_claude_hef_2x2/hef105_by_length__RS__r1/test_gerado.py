import pytest
from alvo import by_length


# ---------------------------------------------------------------------------
# R1 — Ordena inteiros entre 1 e 9 (inclusive), inverte e mapeia para nomes.
# ---------------------------------------------------------------------------

def test_r1_exemplo_da_docstring():
    arr = [2, 1, 1, 4, 5, 8, 2, 3]
    assert by_length(arr) == ["Eight", "Five", "Four", "Three", "Two", "Two", "One", "One"]


def test_r1_exemplo_com_numeros_estranhos_da_docstring():
    arr = [1, -1, 55]
    assert by_length(arr) == ["One"]


def test_r1_mapeamento_completo_1_a_9():
    arr = [1, 2, 3, 4, 5, 6, 7, 8, 9]
    assert by_length(arr) == [
        "Nine", "Eight", "Seven", "Six", "Five", "Four", "Three", "Two", "One",
    ]


def test_r1_mapeamento_individual_cada_digito():
    expected = {
        1: "One", 2: "Two", 3: "Three", 4: "Four", 5: "Five",
        6: "Six", 7: "Seven", 8: "Eight", 9: "Nine",
    }
    for digit, name in expected.items():
        assert by_length([digit]) == [name]


def test_r1_ordenacao_decrescente_antes_do_mapeamento():
    # Ordem de entrada embaralhada: a saída deve ser decrescente pelo valor.
    assert by_length([3, 9, 1, 7]) == ["Nine", "Seven", "Three", "One"]


# ---------------------------------------------------------------------------
# R1 (caso vazio) — Array vazio retorna array vazio.
# ---------------------------------------------------------------------------

def test_r1_array_vazio_retorna_lista_vazia():
    assert by_length([]) == []


def test_r1_retorno_e_lista_para_array_vazio():
    assert isinstance(by_length([]), list)


# ---------------------------------------------------------------------------
# R1 (valores-limite) — Fronteiras 0/1 e 9/10 e demais números fora do intervalo.
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_zero_e_ignorado():
    assert by_length([0]) == []


def test_r1_limite_inferior_um_e_aceito():
    assert by_length([1]) == ["One"]


def test_r1_limite_superior_nove_e_aceito():
    assert by_length([9]) == ["Nine"]


def test_r1_limite_superior_dez_e_ignorado():
    assert by_length([10]) == []


def test_r1_numeros_negativos_sao_ignorados():
    assert by_length([-1, -5, -9]) == []


def test_r1_numeros_grandes_sao_ignorados():
    assert by_length([55, 100, 1000]) == []


def test_r1_zero_e_negativos_misturados_com_validos():
    assert by_length([0, 1, -1, 9, 10]) == ["Nine", "One"]


# ---------------------------------------------------------------------------
# R1 (entradas inválidas) — Itens que não são int válidos são descartados
# pelo bloco try/except (KeyError ao buscar em dic).
# ---------------------------------------------------------------------------

def test_r1_floats_nao_mapeados_sao_ignorados():
    # 1.0 == 1 e hash(1.0) == hash(1): o dicionário encontra a chave 1.
    # 2.5 não é chave, portanto é descartado.
    assert by_length([2.5]) == []


def test_r1_float_inteiro_equivalente_e_mapeado():
    assert by_length([1.0, 2.0]) == ["Two", "One"]


def test_r1_strings_sao_ignoradas():
    assert by_length(["1", "2"]) == []


def test_r1_none_e_ignorado():
    assert by_length([None]) == []


def test_r1_booleanos_sao_mapeados_como_inteiros():
    # True == 1 e False == 0 em Python: True é mapeado para "One", False é ignorado.
    assert by_length([True, False]) == ["One"]


def test_r1_mistura_de_tipos_invalidos_e_validos():
    assert by_length([3, "x", None, 7, 2.5, 1]) == ["Seven", "Three", "One"]


# ---------------------------------------------------------------------------
# R1 (duplicatas) — Valores repetidos são preservados na saída.
# ---------------------------------------------------------------------------

def test_r1_duplicatas_sao_preservadas():
    assert by_length([5, 5, 5]) == ["Five", "Five", "Five"]


def test_r1_duplicatas_com_ordem_decrescente():
    assert by_length([2, 1, 1, 2]) == ["Two", "Two", "One", "One"]


# ---------------------------------------------------------------------------
# R1 (entrada não modificada) — A função não altera a lista original.
# ---------------------------------------------------------------------------

def test_r1_entrada_original_nao_e_modificada():
    arr = [3, 1, 2]
    by_length(arr)
    assert arr == [3, 1, 2]


# ---------------------------------------------------------------------------
# R1 (caso só com inválidos) — Nenhum elemento válido resulta em lista vazia.
# ---------------------------------------------------------------------------

def test_r1_somente_invalidos_retorna_lista_vazia():
    assert by_length([0, -3, 10, 99]) == []
