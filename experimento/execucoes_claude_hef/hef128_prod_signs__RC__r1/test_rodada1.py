import pytest
from alvo import prod_signs


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_mistura_de_sinais():
    # sinais: +,+,+,- -> produto -1; soma das magnitudes = 9
    assert prod_signs([1, 2, 2, -4]) == -9


def test_r1_exemplo_docstring_contem_zero():
    assert prod_signs([0, 1]) == 0


def test_r1_exemplo_docstring_lista_vazia_retorna_none():
    assert prod_signs([]) is None


# ---------------------------------------------------------------------------
# R1 - Caminho: `if not arr` (lista vazia vs. não vazia)
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_none_caminho_if_verdadeiro():
    assert prod_signs([]) is None


def test_r1_lista_com_um_elemento_nao_vazia_caminho_if_falso():
    # Limite: menor entrada não vazia
    assert prod_signs([5]) == 5


def test_r1_lista_nao_vazia_nao_retorna_none():
    assert prod_signs([3]) is not None


# ---------------------------------------------------------------------------
# R1 - Caminho: `0 in arr` (presença vs. ausência de zero)
# ---------------------------------------------------------------------------

def test_r1_zero_unico_na_lista_produto_zero():
    assert prod_signs([0]) == 0


def test_r1_zero_no_inicio_produto_zero():
    assert prod_signs([0, -3, 4]) == 0


def test_r1_zero_no_meio_produto_zero():
    assert prod_signs([2, 0, -3]) == 0


def test_r1_zero_no_fim_produto_zero():
    assert prod_signs([2, -3, 0]) == 0


def test_r1_multiplos_zeros_produto_zero():
    assert prod_signs([0, 0, 5, -2]) == 0


def test_r1_sem_zero_usa_sinal_nao_zero():
    # Limite: valor imediatamente próximo de zero (1 e -1) sem zero na lista
    assert prod_signs([1]) == 1
    assert prod_signs([-1]) == -1


# ---------------------------------------------------------------------------
# R1 - Caminho: contagem de negativos -> (-1) ** n (paridade)
# ---------------------------------------------------------------------------

def test_r1_zero_negativos_sinal_positivo():
    # n = 0 (par) -> sinal +1
    assert prod_signs([1, 2, 3]) == 6


def test_r1_um_negativo_sinal_negativo():
    # n = 1 (ímpar) -> sinal -1
    assert prod_signs([1, -2, 3]) == -6


def test_r1_dois_negativos_sinal_positivo():
    # n = 2 (par) -> sinal +1
    assert prod_signs([-1, -2, 3]) == 6


def test_r1_tres_negativos_sinal_negativo():
    # n = 3 (ímpar) -> sinal -1
    assert prod_signs([-1, -2, -3]) == -6


def test_r1_quatro_negativos_sinal_positivo():
    assert prod_signs([-1, -2, -3, -4]) == 10


def test_r1_todos_negativos_quantidade_impar_sinal_negativo():
    assert prod_signs([-7]) == -7


def test_r1_todos_negativos_quantidade_par_sinal_positivo():
    assert prod_signs([-7, -8]) == 15


# ---------------------------------------------------------------------------
# R1 - Caminho: soma de magnitudes (abs)
# ---------------------------------------------------------------------------

def test_r1_soma_magnitudes_apenas_positivos():
    assert prod_signs([1, 2, 3, 4]) == 10


def test_r1_soma_magnitudes_com_negativos_usa_valor_absoluto():
    # |-5| + |3| = 8, sinal: 1 negativo -> -1
    assert prod_signs([-5, 3]) == -8


def test_r1_soma_magnitudes_valores_repetidos():
    assert prod_signs([2, 2, 2]) == 6


def test_r1_magnitude_com_grandes_valores():
    assert prod_signs([1000, -2000]) == -3000


# ---------------------------------------------------------------------------
# R1 - Valores-limite e casos de borda
# ---------------------------------------------------------------------------

def test_r1_unico_negativo_limite_inferior_de_sinal():
    assert prod_signs([-1]) == -1


def test_r1_lista_so_com_um_zero_retorna_zero_nao_none():
    result = prod_signs([0])
    assert result == 0
    assert result is not None


def test_r1_lista_com_zero_e_negativo_retorna_zero():
    assert prod_signs([0, -1]) == 0


def test_r1_ordem_dos_elementos_nao_altera_resultado():
    assert prod_signs([-4, 2, 2, 1]) == prod_signs([1, 2, 2, -4])


def test_r1_resultado_e_inteiro():
    assert isinstance(prod_signs([1, -2]), int)


def test_r1_retorno_zero_com_zero_nao_e_none():
    assert prod_signs([0, 0]) == 0
    assert prod_signs([0, 0]) is not None


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import prod_signs


def test_r1_zero_presente_resultado_exatamente_zero_lista_longa():
    arr = [5, -7, 11, 0, -13, 17, 19]
    assert prod_signs(arr) == 0


def test_r1_zero_presente_com_muitos_negativos_resultado_zero():
    arr = [-2, -4, -6, -8, 0, -10]
    assert prod_signs(arr) == 0


def test_r1_zero_presente_soma_magnitudes_grande_resultado_zero():
    arr = [1000, 2000, 3000, 0]
    assert prod_signs(arr) == 0


def test_r1_zero_presente_com_um_unico_elemento_nao_zero_alem_do_zero():
    arr = [0, 1]
    assert prod_signs(arr) == 0
    assert prod_signs(arr) != 1


def test_r1_zero_presente_nao_equivale_a_soma_magnitudes():
    arr = [3, 0, 4]
    assert prod_signs(arr) != 7
    assert prod_signs(arr) == 0


def test_r1_zero_presente_com_negativo_nao_equivale_a_soma_com_sinal_negativo():
    arr = [-9, 0]
    assert prod_signs(arr) == 0
    assert prod_signs(arr) != -9


def test_r1_zero_presente_com_positivo_nao_equivale_a_soma_positiva():
    arr = [9, 0]
    assert prod_signs(arr) == 0
    assert prod_signs(arr) != 9
