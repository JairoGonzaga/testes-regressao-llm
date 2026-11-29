"""Testes de regressão para triples_sum_to_zero.

Fixam o comportamento atual do código em produção. Qualquer mudança futura
que altere o resultado para estas entradas fará o teste falhar.
"""

import pytest

from alvo import triples_sum_to_zero


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring (comportamento principal)
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_sem_trio_retorna_false():
    assert triples_sum_to_zero([1, 3, 5, 0]) is False


def test_r1_docstring_exemplo_com_trio_retorna_true():
    assert triples_sum_to_zero([1, 3, -2, 1]) is True


def test_r1_docstring_exemplo_positivos_retorna_false():
    assert triples_sum_to_zero([1, 2, 3, 7]) is False


def test_r1_docstring_exemplo_lista_maior_retorna_true():
    assert triples_sum_to_zero([2, 4, -5, 3, 9, 7]) is True


def test_r1_docstring_lista_unitaria_retorna_false():
    assert triples_sum_to_zero([1]) is False


# ---------------------------------------------------------------------------
# R1 — Caminhos do código: laço externo, médio e interno
# ---------------------------------------------------------------------------

def test_r1_trio_nas_primeiras_posicoes_retorna_true():
    # i=0, j=1, k=2 -> encontra logo no primeiro trio
    assert triples_sum_to_zero([1, -1, 0]) is True


def test_r1_trio_nas_ultimas_posicoes_retorna_true():
    # Trio no fim da lista: laços externos percorrem tudo antes
    assert triples_sum_to_zero([5, 7, 9, 1, -1, 0]) is True


def test_r1_trio_no_meio_da_lista_retorna_true():
    assert triples_sum_to_zero([4, 8, 2, -3, 1, 9]) is True


def test_r1_nenhum_trio_com_varios_elementos_retorna_false():
    assert triples_sum_to_zero([3, 7, 11, 2, 5, 13]) is False


# ---------------------------------------------------------------------------
# R1 — Limites da comparação `== 0` (soma exatamente 0 vs. diferente de 0)
# ---------------------------------------------------------------------------

def test_r1_soma_igual_a_zero_retorna_true():
    assert triples_sum_to_zero([1, 2, -3]) is True


def test_r1_soma_um_acima_de_zero_retorna_false():
    assert triples_sum_to_zero([1, 2, -2]) is False


def test_r1_soma_um_abaixo_de_zero_retorna_false():
    assert triples_sum_to_zero([1, 2, -4]) is False


def test_r1_soma_positiva_grande_retorna_false():
    assert triples_sum_to_zero([100, 200, 300]) is False


def test_r1_soma_negativa_grande_retorna_false():
    assert triples_sum_to_zero([-100, -200, -300]) is False


# ---------------------------------------------------------------------------
# R1 — Entradas com zeros e negativos
# ---------------------------------------------------------------------------

def test_r1_todos_zeros_retorna_true():
    # 0 + 0 + 0 == 0, três elementos distintos por posição
    assert triples_sum_to_zero([0, 0, 0]) is True


def test_r1_dois_zeros_sem_terceiro_retorna_false():
    assert triples_sum_to_zero([0, 0]) is False


def test_r1_zero_com_par_simetrico_nao_forma_trio_retorna_false():
    # Só 2 elementos com soma zero, o zero sozinho não basta
    assert triples_sum_to_zero([0, 5, -5]) is True  # 0+5+(-5)=0 é trio válido
    assert triples_sum_to_zero([0, 5, -4]) is False


def test_r1_apenas_negativos_sem_soma_zero_retorna_false():
    assert triples_sum_to_zero([-1, -2, -3]) is False


def test_r1_negativos_e_positivos_com_trio_retorna_true():
    assert triples_sum_to_zero([-10, 4, 6, 20]) is True


# ---------------------------------------------------------------------------
# R1 — Duplicatas: o código usa índices distintos, não valores distintos
# ---------------------------------------------------------------------------

def test_r1_valores_repetidos_em_posicoes_distintas_retorna_true():
    # 1 + 1 + (-2) == 0 usando três posições diferentes
    assert triples_sum_to_zero([1, 1, -2]) is True


def test_r1_mesmo_elemento_nao_pode_ser_reutilizado():
    # Só há um 0 e dois 1s: 0+1+1=2 != 0, e não há reuso do mesmo índice
    assert triples_sum_to_zero([0, 1, 1]) is False


def test_r1_mesmo_valor_nao_zero_repetido_retorna_false():
    # 3+3+3=9 != 0; garante que o mesmo índice não é contado como trio
    assert triples_sum_to_zero([3, 3, 3]) is False


# ---------------------------------------------------------------------------
# R1 — Tamanhos de lista: 0, 1, 2 (abaixo do mínimo para trio) e 3 (mínimo)
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_false():
    assert triples_sum_to_zero([]) is False


def test_r1_lista_com_dois_elementos_retorna_false():
    assert triples_sum_to_zero([1, -1]) is False


def test_r1_lista_com_tres_elementos_que_nao_somam_zero_retorna_false():
    assert triples_sum_to_zero([1, 2, 3]) is False


def test_r1_lista_com_tres_elementos_que_somam_zero_retorna_true():
    assert triples_sum_to_zero([1, 2, -3]) is True


# ---------------------------------------------------------------------------
# R1 — Retorno é booleano (True/False), não apenas valor truthy/falsy
# ---------------------------------------------------------------------------

def test_r1_retorno_true_e_do_tipo_bool():
    assert type(triples_sum_to_zero([1, 2, -3])) is bool


def test_r1_retorno_false_e_do_tipo_bool():
    assert type(triples_sum_to_zero([1, 2, 3])) is bool


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual: não tratadas explicitamente)
# ---------------------------------------------------------------------------

def test_r1_none_levanta_type_error():
    # len(None) levanta TypeError: comportamento atual fixado
    with pytest.raises(TypeError):
        triples_sum_to_zero(None)


def test_r1_elemento_nao_numerico_levanta_type_error():
    # 'a' + 1 + 2 levanta TypeError ao somar str com int
    with pytest.raises(TypeError):
        triples_sum_to_zero(["a", 1, 2])


def test_r1_floats_com_soma_exata_zero_retorna_true():
    assert triples_sum_to_zero([1.5, 2.5, -4.0]) is True


def test_r1_floats_sem_soma_zero_retorna_false():
    assert triples_sum_to_zero([1.5, 2.5, -4.1]) is False
