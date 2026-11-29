import pytest
from alvo import sort_array


# R1 — Lista vazia retorna lista vazia
def test_r1_lista_vazia_retorna_lista_vazia():
    assert sort_array([]) == []


# R1 — Elemento único: primeiro == último, soma = 2*x, sempre par -> descendente (trivial)
def test_r1_elemento_unico_retorna_mesmo_elemento():
    assert sort_array([5]) == [5]


def test_r1_elemento_unico_zero():
    assert sort_array([0]) == [0]


# R1 — Soma par (first + last par) -> ordem decrescente
def test_r1_soma_par_ordena_decrescente_exemplo_7_elementos():
    # first=6? não: first=2, last=6 -> soma 8 (par) -> decrescente
    assert sort_array([2, 4, 3, 0, 1, 5, 6]) == [6, 5, 4, 3, 2, 1, 0]


def test_r1_soma_par_ordena_decrescente_primeiro_e_ultimo_zero():
    # first=0, last=0 -> soma 0 (par)
    assert sort_array([0, 3, 1, 2, 0]) == [3, 2, 1, 0, 0]


def test_r1_soma_par_com_ambos_impares():
    # first=1, last=3 -> soma 4 (par) -> decrescente
    assert sort_array([1, 5, 2, 3]) == [5, 3, 2, 1]


# R1 — Soma ímpar -> ordem crescente
def test_r1_soma_impar_ordena_crescente_exemplo_6_elementos():
    # first=2, last=5 -> soma 7 (ímpar) -> crescente
    assert sort_array([2, 4, 3, 0, 1, 5]) == [0, 1, 2, 3, 4, 5]


def test_r1_soma_impar_com_primeiro_zero():
    # first=0, last=1 -> soma 1 (ímpar) -> crescente
    assert sort_array([0, 9, 4, 1]) == [0, 1, 4, 9]


def test_r1_soma_impar_com_ultimo_zero():
    # first=1, last=0 -> soma 1 (ímpar) -> crescente
    assert sort_array([1, 9, 4, 0]) == [0, 1, 4, 9]


# R1 — Limites da paridade: soma par no limite inferior (2 = 1+1) e ímpar no (1 = 0+1)
def test_r1_limite_soma_dois_um_mais_um_descendente():
    # first=1, last=1 -> soma 2 (par) -> decrescente
    assert sort_array([1, 3, 2, 1]) == [3, 2, 1, 1]


def test_r1_limite_soma_um_zero_mais_um_crescente():
    # first=0, last=1 -> soma 1 (ímpar) -> crescente
    assert sort_array([0, 2, 1]) == [0, 1, 2]


# R1 — Dois elementos (menor caso não trivial), ambos os ramos
def test_r1_dois_elementos_soma_impar_crescente():
    # first=1, last=2 -> soma 3 (ímpar)
    assert sort_array([2, 1]) == [1, 2]


def test_r1_dois_elementos_soma_par_decrescente():
    # first=2, last=2 -> soma 4 (par)
    assert sort_array([2, 2]) == [2, 2]
    # first=3, last=1 -> soma 4 (par)
    assert sort_array([1, 3]) == [3, 1]


# R1 — Duplicatas preservadas em ambas as direções


def test_r1_duplicatas_em_ordem_decrescente():
    # first=3, last=3 -> soma 6 (par)
    assert sort_array([3, 1, 3, 1, 3]) == [3, 3, 3, 1, 1]


# R1 — Valores grandes (sem limite superior no código)


def test_r1_valores_grandes_decrescente():
    # first=10**9, last=10**9 -> soma par
    assert sort_array([10**9, 5, 10**9]) == [10**9, 10**9, 5]


# R1 — Entrada não é modificada (regra "don't change the given array")
def test_r1_nao_modifica_array_original_crescente():
    original = [2, 4, 3, 0, 1, 5]
    copia = list(original)
    sort_array(original)
    assert original == copia


def test_r1_nao_modifica_array_original_decrescente():
    original = [2, 4, 3, 0, 1, 5, 6]
    copia = list(original)
    sort_array(original)
    assert original == copia


# R1 — Retorna novo objeto (cópia), não o mesmo objeto da entrada
def test_r1_retorna_novo_objeto_lista_vazia():
    entrada = []
    assert sort_array(entrada) is not entrada


def test_r1_retorna_novo_objeto_nao_vazia():
    entrada = [2, 4, 3, 0, 1, 5]
    assert sort_array(entrada) is not entrada


# R1 — Entradas inválidas: o código não as trata explicitamente.
# Lista com negativos ainda é ordenada (o código não valida).
def test_r1_aceita_negativos_sem_validar_crescente():
    # first=-1, last=0 -> soma -1 (% 2 em Python == 1, ímpar) -> crescente
    assert sort_array([-1, 5, 0]) == [-1, 0, 5]


def test_r1_aceita_negativos_sem_validar_decrescente():
    # first=-2, last=0 -> soma -2 (% 2 == 0, par) -> decrescente
    assert sort_array([-2, 1, 0]) == [1, 0, -2]


# R1 — Entrada não-lista: tupla é aceita por len/indexação/sorted
def test_r1_aceita_tupla_retorna_lista():
    assert sort_array((2, 4, 3, 0, 1, 5)) == [0, 1, 2, 3, 4, 5]


# R1 — None: o código levanta TypeError ao chamar len(None)
def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        sort_array(None)


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import sort_array


# R1 — Soma par com diferença entre first e last (5+1=6, 5-1=4): decrescente
def test_r1_soma_par_com_primeiro_maior_que_ultimo_decrescente():
    assert sort_array([5, 2, 1]) == [5, 2, 1]


# R1 — Soma ímpar com first > last (4+1=5, 4-1=3): crescente
def test_r1_soma_impar_com_primeiro_maior_que_ultimo_crescente():
    assert sort_array([4, 9, 1]) == [1, 4, 9]


# R1 — Soma ímpar com first < last (1+4=5, 1-4=-3): crescente
def test_r1_soma_impar_com_ultimo_maior_que_primeiro_crescente():
    assert sort_array([1, 9, 4]) == [1, 4, 9]


# R1 — Soma par com first < last (2+6=8, 2-6=-4): decrescente
def test_r1_soma_par_com_ultimo_maior_que_primeiro_decrescente():
    assert sort_array([2, 9, 1, 6]) == [9, 6, 2, 1]


# R1 — Soma ímpar com valores grandes e diferença grande (1000+3=1003, 1000-3=997)
def test_r1_soma_impar_valores_grandes_diferenca_grande_crescente():
    assert sort_array([1000, 7, 3]) == [3, 7, 1000]


# R1 — Soma par com valores grandes e diferença grande (1000+4=1004, 1000-4=996)
def test_r1_soma_par_valores_grandes_diferenca_grande_decrescente():
    assert sort_array([1000, 7, 4]) == [1000, 7, 4]


# ---- testes adicionais (rodada 2) ----
# Nenhum teste adicional: a mutação `+` -> `-` na expressão de paridade é
# matematicamente equivalente ao original, pois (a+b) e (a-b) sempre têm a
# mesma paridade. Não existe entrada que passe no código atual e falhe nessa versão.
