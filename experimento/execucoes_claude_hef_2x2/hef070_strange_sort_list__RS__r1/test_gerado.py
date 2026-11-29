import pytest

from alvo import strange_sort_list


# ---------------------------------------------------------------------------
# R1 — Ordem "estranha": começa pelo mínimo, depois máximo do restante,
#      depois mínimo, e assim por diante, alternando.
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_quatro_elementos():
    assert strange_sort_list([1, 2, 3, 4]) == [1, 4, 2, 3]


def test_r1_todos_iguais_retorna_mesma_lista():
    assert strange_sort_list([5, 5, 5, 5]) == [5, 5, 5, 5]


def test_r1_lista_vazia_retorna_lista_vazia():
    assert strange_sort_list([]) == []


def test_r1_elemento_unico():
    assert strange_sort_list([7]) == [7]


def test_r1_dois_elementos_comeca_pelo_minimo():
    assert strange_sort_list([2, 1]) == [1, 2]


def test_r1_dois_elementos_ordenados():
    assert strange_sort_list([1, 2]) == [1, 2]


def test_r1_tres_elementos_numero_impar_de_itens():
    # min=1, max=3, restante=2
    assert strange_sort_list([3, 1, 2]) == [1, 3, 2]


def test_r1_lista_ja_em_ordem_crescente_longa():
    assert strange_sort_list([1, 2, 3, 4, 5]) == [1, 5, 2, 4, 3]


def test_r1_lista_em_ordem_decrescente():
    assert strange_sort_list([5, 4, 3, 2, 1]) == [1, 5, 2, 4, 3]


def test_r1_lista_desordenada_seis_elementos():
    assert strange_sort_list([9, 2, 7, 4, 5, 1]) == [1, 9, 2, 7, 4, 5]


def test_r1_numeros_negativos():
    assert strange_sort_list([-3, -1, -2, 0]) == [-3, 0, -2, -1]


def test_r1_mistura_negativos_e_positivos():
    assert strange_sort_list([4, -4, 0, 2]) == [-4, 4, 0, 2]


def test_r1_duplicados_com_valores_distintos():
    # min=1, max=3, min=2 (restante [2,2]) -> alterna: 1,3,2,2
    assert strange_sort_list([1, 2, 2, 3]) == [1, 3, 2, 2]


def test_r1_duplicados_no_minimo():
    assert strange_sort_list([1, 1, 2, 2]) == [1, 2, 1, 2]


def test_r1_duplicados_no_maximo():
    assert strange_sort_list([1, 3, 3, 2]) == [1, 3, 2, 3]


def test_r1_zero_como_unico_elemento():
    assert strange_sort_list([0]) == [0]


def test_r1_dois_elementos_iguais():
    assert strange_sort_list([4, 4]) == [4, 4]


# ---------------------------------------------------------------------------
# R1 (caminhos de controle) — alternância do flag `switch` e laço `while`
# ---------------------------------------------------------------------------

def test_r1_primeiro_passo_sempre_minimo_ramo_switch_true():
    # Com switch=True inicial, o primeiro item é sempre o mínimo.
    assert strange_sort_list([10, 20, 30])[0] == 10


def test_r1_segundo_passo_sempre_maximo_ramo_switch_false():
    # Após o primeiro passo, switch vira False e o segundo item é o máximo do restante.
    assert strange_sort_list([10, 20, 30])[1] == 30


def test_r1_terceiro_passo_volta_ao_minimo():
    # Ramo switch=True é reativado no terceiro passo.
    assert strange_sort_list([10, 20, 30, 40])[2] == 20


def test_r1_quarto_passo_volta_ao_maximo():
    assert strange_sort_list([10, 20, 30, 40])[3] == 30


def test_r1_laco_while_executa_zero_vezes_para_lista_vazia():
    assert strange_sort_list([]) == []


def test_r1_laco_while_executa_uma_vez():
    assert strange_sort_list([42]) == [42]


def test_r1_laco_while_executa_varias_vezes():
    assert strange_sort_list([3, 1, 4, 1, 5, 9, 2, 6]) == [1, 9, 1, 6, 2, 5, 3, 4]


# ---------------------------------------------------------------------------
# R1 (valores-limite) — tamanhos e extremos
# ---------------------------------------------------------------------------

def test_r1_limite_inferior_tamanho_zero():
    assert strange_sort_list([]) == []


def test_r1_limite_tamanho_um():
    assert strange_sort_list([1]) == [1]


def test_r1_limite_tamanho_dois_ordem_inversa():
    assert strange_sort_list([9, 8]) == [8, 9]


def test_r1_limite_valores_grandes():
    assert strange_sort_list([10**9, -10**9, 0]) == [-10**9, 10**9, 0]


# ---------------------------------------------------------------------------
# R1 (efeitos colaterais) — a função remove itens de `lst` (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_efeito_colateral_lista_original_esvaziada():
    original = [1, 2, 3, 4]
    strange_sort_list(original)
    assert original == []


def test_r1_efeito_colateral_lista_vazia_permanece_vazia():
    original = []
    strange_sort_list(original)
    assert original == []


def test_r1_retorno_e_nova_lista_objeto_distinto():
    original = [1, 2, 3]
    resultado = strange_sort_list(original)
    assert resultado is not original


# ---------------------------------------------------------------------------
# R1 (entradas inválidas) — comportamento atual com tipos não suportados
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        strange_sort_list(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        strange_sort_list(5)


def test_r1_entrada_string_levanta_attribute_error():
    # str não possui .remove, então falha no laço.
    with pytest.raises(AttributeError):
        strange_sort_list("abc")


def test_r1_entrada_tupla_levanta_attribute_error():
    # tuplas não possuem .remove
    with pytest.raises(AttributeError):
        strange_sort_list((1, 2, 3))


def test_r1_lista_com_tipos_mistos_levanta_type_error():
    # min/max não comparam int com str.
    with pytest.raises(TypeError):
        strange_sort_list([1, "a", 2])
