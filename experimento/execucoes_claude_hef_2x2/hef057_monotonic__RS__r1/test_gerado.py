import pytest

from alvo import monotonic


# R1 — Lista com elementos monotonicamente crescentes ou decrescentes retorna True.


def test_r1_exemplo_crescente_docstring():
    assert monotonic([1, 2, 4, 20]) is True


def test_r1_exemplo_nao_monotonico_docstring():
    assert monotonic([1, 20, 4, 10]) is False


def test_r1_exemplo_decrescente_docstring():
    assert monotonic([4, 1, 0, -10]) is True


def test_r1_lista_vazia_e_monotonica():
    # sorted([]) == [] -> primeiro ramo do if verdadeiro
    assert monotonic([]) is True


def test_r1_um_elemento_e_monotonico():
    assert monotonic([7]) is True


def test_r1_dois_elementos_crescentes():
    assert monotonic([1, 2]) is True


def test_r1_dois_elementos_decrescentes():
    assert monotonic([2, 1]) is True


def test_r1_dois_elementos_iguais():
    # igual a sorted e a sorted(reverse=True)
    assert monotonic([3, 3]) is True


def test_r1_todos_elementos_iguais():
    assert monotonic([5, 5, 5, 5]) is True


def test_r1_crescente_com_repeticoes_consecutivas():
    assert monotonic([1, 1, 2, 2, 3]) is True


def test_r1_decrescente_com_repeticoes_consecutivas():
    assert monotonic([3, 3, 2, 2, 1]) is True


def test_r1_crescente_com_negativos():
    assert monotonic([-10, -3, 0, 4]) is True


def test_r1_decrescente_com_negativos():
    assert monotonic([0, -1, -5, -10]) is True


def test_r1_crescente_com_zero_no_limite():
    assert monotonic([0, 0, 1]) is True


def test_r1_decrescente_com_zero_no_limite():
    assert monotonic([1, 0, 0]) is True


def test_r1_crescente_com_floats():
    assert monotonic([0.1, 0.5, 2.25]) is True


def test_r1_decrescente_com_floats():
    assert monotonic([2.25, 0.5, 0.1]) is True


def test_r1_crescente_com_tipos_mistos_numericos():
    # int e float comparáveis entre si
    assert monotonic([1, 1.5, 2, 3.0]) is True


def test_r1_nao_monotonico_sobe_depois_desce():
    assert monotonic([1, 3, 2]) is False


def test_r1_nao_monotonico_desce_depois_sobe():
    assert monotonic([3, 1, 2]) is False


def test_r1_nao_monotonico_quase_crescente_ultimo_menor():
    # falha só na última comparação: limite do lado "crescente"
    assert monotonic([1, 2, 3, 2]) is False


def test_r1_nao_monotonico_quase_decrescente_ultimo_maior():
    # falha só na última comparação: limite do lado "decrescente"
    assert monotonic([3, 2, 1, 2]) is False


def test_r1_nao_monotonico_primeiro_par_inverte_depois_crescente():
    assert monotonic([2, 1, 3, 4]) is False


def test_r1_nao_monotonico_com_negativos_e_positivos():
    assert monotonic([-1, 5, -2]) is False


def test_r1_nao_monotonico_com_repeticao_no_meio():
    # [1,2,2,1] não é crescente nem decrescente
    assert monotonic([1, 2, 2, 1]) is False


def test_r1_nao_monotonico_padrao_intercalado():
    assert monotonic([1, 2, 1, 2]) is False


def test_r1_lista_de_strings_crescente():
    # comparação lexicográfica: o código aceita strings
    assert monotonic(["a", "b", "c"]) is True


def test_r1_lista_de_strings_nao_monotonica():
    assert monotonic(["a", "c", "b"]) is False


def test_r1_retorno_e_booleano_estrito():
    assert type(monotonic([1, 2])) is bool
    assert type(monotonic([2, 1])) is bool
    assert type(monotonic([1, 3, 2])) is bool


def test_r1_nao_modifica_lista_original():
    # sorted() cria cópia; a entrada não deve ser alterada
    entrada = [3, 1, 2]
    monotonic(entrada)
    assert entrada == [3, 1, 2]


def test_r1_tupla_nao_e_list_mas_comparacao_com_sorted_retorna_false():
    # Fixa o comportamento atual: tuple != list, então o código retorna False
    # mesmo para sequência monotônica.
    assert monotonic((1, 2, 3)) is False


def test_r1_entrada_invalida_none_levanta_erro():
    # sorted(None) -> TypeError no primeiro ramo
    with pytest.raises(TypeError):
        monotonic(None)


def test_r1_entrada_invalida_inteiro_levanta_erro():
    with pytest.raises(TypeError):
        monotonic(5)


def test_r1_lista_com_tipos_incomparaveis_levanta_erro():
    # sorted([1, "a"]) -> TypeError
    with pytest.raises(TypeError):
        monotonic([1, "a"])
