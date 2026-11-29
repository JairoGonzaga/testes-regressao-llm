"""Testes de regressão para pairs_sum_to_zero.

Fixam o comportamento atual do código em produção: se alguma mudança futura
alterar o resultado para estas entradas, o teste correspondente falhará.
"""
import pytest

from alvo import pairs_sum_to_zero


# ---------------------------------------------------------------------------
# R1 — Retorna True se existirem dois elementos DISTINTOS (por posição) cuja
#      soma seja zero; caso contrário, False.
# ---------------------------------------------------------------------------

# Exemplos da docstring (valores esperados = comportamento atual)

def test_r1_exemplo_docstring_sem_par_com_zero_isolado():
    # Zero sozinho não forma par com outro elemento que some zero
    assert pairs_sum_to_zero([1, 3, 5, 0]) is False


def test_r1_exemplo_docstring_sem_par_com_duplicata_positiva():
    # 1 + 1 == 2, não zero; -2 não tem par simétrico
    assert pairs_sum_to_zero([1, 3, -2, 1]) is False


def test_r1_exemplo_docstring_todos_positivos():
    assert pairs_sum_to_zero([1, 2, 3, 7]) is False


def test_r1_exemplo_docstring_com_par_valido():
    # -5 + 5 == 0 (posições 2 e 4)
    assert pairs_sum_to_zero([2, 4, -5, 3, 5, 7]) is True


def test_r1_exemplo_docstring_elemento_unico():
    assert pairs_sum_to_zero([1]) is False


# ---------------------------------------------------------------------------
# R1 — Caminhos de controle do código
#   * laço externo (for i, l1 in enumerate(l)) com 0 iterações (lista vazia)
#   * laço interno (for j in range(i + 1, len(l))) com 0 iterações
#     (ocorre quando i é o último índice)
#   * if l1 + l[j] == 0: verdadeiro (retorna True) e falso (continua)
#   * return False final após esgotar os laços
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_false():
    # Laço externo nunca executa -> return False final
    assert pairs_sum_to_zero([]) is False


def test_r1_lista_com_dois_elementos_soma_zero_retorna_true():
    # Menor entrada possível que atinge o if verdadeiro
    assert pairs_sum_to_zero([3, -3]) is True


def test_r1_lista_com_dois_elementos_soma_nao_zero_retorna_false():
    # Laço interno executa uma vez, if falso, sai com False
    assert pairs_sum_to_zero([3, -2]) is False


def test_r1_par_no_inicio_da_lista_retorna_true():
    # if verdadeiro na primeira iteração do laço externo
    assert pairs_sum_to_zero([4, -4, 9]) is True


def test_r1_par_no_fim_da_lista_retorna_true():
    # if verdadeiro apenas na última combinação possível
    assert pairs_sum_to_zero([9, 8, 7, -7]) is True


def test_r1_par_envolvendo_ultimo_elemento_como_segundo_membro():
    # Último elemento completa o par com o primeiro
    assert pairs_sum_to_zero([-6, 1, 2, 6]) is True


def test_r1_laco_interno_vazio_no_ultimo_indice_sem_par():
    # Quando i é o último índice, range(i+1, len) é vazio; nenhum par possível
    assert pairs_sum_to_zero([1, 2, 3, 10]) is False


# ---------------------------------------------------------------------------
# R1 — "Dois elementos DISTINTOS" (distintos por posição, não por valor)
# ---------------------------------------------------------------------------

def test_r1_elemento_zero_sozinho_nao_forma_par():
    # 0 + 0 == 0 exigiria o mesmo índice; código não compara i consigo mesmo
    assert pairs_sum_to_zero([0]) is False


def test_r1_dois_zeros_formam_par_valido():
    # Duas posições distintas com valor 0: soma 0 -> True
    assert pairs_sum_to_zero([0, 0]) is True


def test_r1_tres_zeros_formam_par_valido():
    assert pairs_sum_to_zero([0, 0, 0]) is True


def test_r1_zero_com_nao_zero_nao_forma_par():
    assert pairs_sum_to_zero([0, 1]) is False


def test_r1_valor_isolado_nao_pareia_consigo_mesmo():
    # 5 + 5 != 0, e -5 ausente: deve ser False
    assert pairs_sum_to_zero([5]) is False


def test_r1_duplicata_nao_nula_nao_forma_zero():
    # 2 + 2 == 4, não zero
    assert pairs_sum_to_zero([2, 2]) is False


# ---------------------------------------------------------------------------
# R1 — Valores-limite da comparação `== 0`
# ---------------------------------------------------------------------------

def test_r1_soma_um_nao_e_zero():
    assert pairs_sum_to_zero([1, 0]) is False


def test_r1_soma_menos_um_nao_e_zero():
    assert pairs_sum_to_zero([-1, 0]) is False


def test_r1_soma_um_com_menos_um_e_zero():
    assert pairs_sum_to_zero([1, -1]) is True


def test_r1_soma_dois_com_menos_dois_e_zero():
    assert pairs_sum_to_zero([2, -2]) is True


def test_r1_quase_par_diferenca_de_um_retorna_false():
    # -3 + 2 == -1, não zero
    assert pairs_sum_to_zero([-3, 2]) is False


# ---------------------------------------------------------------------------
# R1 — Tipos de entrada e valores grandes (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_inteiros_grandes_com_par_valido():
    assert pairs_sum_to_zero([10**12, -(10**12)]) is True


def test_r1_inteiros_grandes_sem_par():
    assert pairs_sum_to_zero([10**12, -(10**12) + 1]) is False


def test_r1_negativos_sem_positivo_correspondente():
    assert pairs_sum_to_zero([-1, -2, -3]) is False


def test_r1_varios_pares_retorna_true():
    assert pairs_sum_to_zero([1, -1, 2, -2]) is True


def test_r1_par_nao_adjacente_retorna_true():
    assert pairs_sum_to_zero([7, 100, -7]) is True


def test_r1_ordem_invertida_do_par_retorna_true():
    # Mesmo par em ordem inversa (negativo antes do positivo)
    assert pairs_sum_to_zero([-9, 9]) is True


def test_r1_lista_com_muitos_elementos_sem_par():
    assert pairs_sum_to_zero(list(range(1, 101))) is False


def test_r1_lista_com_muitos_elementos_com_par_no_meio():
    entrada = list(range(1, 50)) + [-25] + list(range(50, 100))
    assert pairs_sum_to_zero(entrada) is True
