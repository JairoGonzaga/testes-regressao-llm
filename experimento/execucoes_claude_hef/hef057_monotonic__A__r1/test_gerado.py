import pytest

from alvo import monotonic


# R1 — A lista é monotônica (crescente ou decrescente) => True
# Exemplos da docstring


def test_r1_crescente_exemplo_docstring():
    assert monotonic([1, 2, 4, 20]) is True


def test_r1_nao_monotonica_exemplo_docstring():
    assert monotonic([1, 20, 4, 10]) is False


def test_r1_decrescente_exemplo_docstring():
    assert monotonic([4, 1, 0, -10]) is True


# R1 — Casos de fronteira: listas com 0, 1 ou 2 elementos são monotônicas


def test_r1_lista_vazia_fronteira():
    assert monotonic([]) is True


def test_r1_um_elemento_fronteira():
    assert monotonic([7]) is True


def test_r1_dois_elementos_crescentes_fronteira():
    assert monotonic([1, 2]) is True


def test_r1_dois_elementos_decrescentes_fronteira():
    assert monotonic([2, 1]) is True


# R1 — Crescente estrito e decrescente estrito


def test_r1_crescente_estrito():
    assert monotonic([1, 2, 3, 4, 5]) is True


def test_r1_decrescente_estrito():
    assert monotonic([5, 4, 3, 2, 1]) is True


# R1 — Sequências com elementos repetidos (não decrescem nem crescem estritamente)


def test_r1_iguais_todos_elementos():
    assert monotonic([3, 3, 3, 3]) is True


def test_r1_crescente_com_repeticoes():
    assert monotonic([1, 2, 2, 3]) is True


def test_r1_decrescente_com_repeticoes():
    assert monotonic([4, 4, 2, 2, 1]) is True


# R1 — Sequência que sobe e desce => não monotônica


def test_r1_sobe_depois_desce_nao_monotonica():
    assert monotonic([1, 3, 2]) is False


def test_r1_desce_depois_sobe_nao_monotonica():
    assert monotonic([3, 1, 2]) is False


def test_r1_nao_monotonica_no_fim_da_lista():
    assert monotonic([1, 2, 3, 4, 2]) is False


# R1 — Valores negativos, zero e mistura de sinais


def test_r1_negativos_crescentes():
    assert monotonic([-10, -5, -1, 0, 3]) is True


def test_r1_negativos_decrescentes():
    assert monotonic([3, 0, -1, -5, -10]) is True


def test_r1_nao_monotonica_com_negativos():
    assert monotonic([-1, 0, -2]) is False


# R1 — Valores de ponto flutuante


def test_r1_floats_crescentes():
    assert monotonic([0.1, 0.5, 1.25]) is True


def test_r1_floats_nao_monotonicos():
    assert monotonic([0.1, 0.5, 0.2]) is False


# R1 — Retorno é um booleano


@pytest.mark.parametrize(
    "entrada",
    [
        [1, 2, 4, 20],
        [1, 20, 4, 10],
        [],
        [5],
    ],
)
def test_r1_retorno_e_booleano(entrada):
    assert isinstance(monotonic(entrada), bool)
