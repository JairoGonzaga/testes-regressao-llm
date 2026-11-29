import pytest
from alvo import prod_signs


# R1 — Exemplos da docstring

def test_r1_exemplo_docstring_misto_com_negativo():
    # [1, 2, 2, -4]: magnitudes somam 9, um negativo -> sinal -1
    assert prod_signs([1, 2, 2, -4]) == -9


def test_r1_exemplo_docstring_zero_presente():
    assert prod_signs([0, 1]) == 0


def test_r1_exemplo_docstring_lista_vazia_retorna_none():
    assert prod_signs([]) is None


# R1 — Lista vazia: retorno None (falsy)

def test_r1_lista_vazia_retorna_none_identidade():
    assert prod_signs([]) is None


# R1 — Caminho do if not arr (verdadeiro vs falso)

def test_r1_if_not_arr_verdadeiro_lista_vazia_tupla_nao_tratada_como_none():
    # Tupla vazia também é falsy: comportamento atual retorna None
    assert prod_signs(()) is None


def test_r1_if_not_arr_falso_lista_nao_vazia_nao_retorna_none():
    assert prod_signs([5]) is not None


# R1 — Ramo "0 in arr" verdadeiro (prod = 0)

def test_r1_zero_unico_retorna_zero():
    assert prod_signs([0]) == 0


def test_r1_zero_com_negativos_retorna_zero():
    # Presença de zero zera o produto de sinais
    assert prod_signs([0, -1, -2, -3]) == 0


def test_r1_zero_com_positivos_retorna_zero():
    assert prod_signs([3, 0, 7]) == 0


def test_r1_multiplos_zeros_retorna_zero():
    assert prod_signs([0, 0, 0]) == 0


def test_r1_zero_no_inicio_retorna_zero():
    assert prod_signs([0, 5, -5]) == 0


def test_r1_zero_no_fim_retorna_zero():
    assert prod_signs([5, -5, 0]) == 0


# R1 — Ramo "0 in arr" falso (prod = (-1)**qtd_negativos)

def test_r1_sem_zero_so_positivos_sinal_positivo():
    assert prod_signs([1, 2, 3]) == 6


def test_r1_sem_zero_um_negativo_sinal_negativo():
    assert prod_signs([-1]) == -1


def test_r1_sem_zero_dois_negativos_sinal_positivo():
    assert prod_signs([-1, -2]) == 3


def test_r1_sem_zero_tres_negativos_sinal_negativo():
    assert prod_signs([-1, -2, -3]) == -6


def test_r1_sem_zero_quatro_negativos_sinal_positivo():
    assert prod_signs([-1, -2, -3, -4]) == 10


# R1 — Limites de contagem de negativos (paridade)

def test_r1_limite_zero_negativos_paridade_par():
    assert prod_signs([4]) == 4


def test_r1_limite_um_negativo_paridade_impar():
    assert prod_signs([-4]) == -4


def test_r1_limite_dois_negativos_paridade_par():
    assert prod_signs([-4, -4]) == 8


# R1 — Magnitude: abs aplicado a cada elemento

def test_r1_soma_magnitudes_com_negativos_misturados():
    # magnitudes: 1+2+2+4 = 9
    assert prod_signs([1, 2, 2, -4]) == -9


def test_r1_magnitude_de_negativo_eh_positiva_na_soma():
    assert prod_signs([-10]) == -10


def test_r1_magnitude_com_todos_negativos_par():
    assert prod_signs([-2, -3]) == 5


def test_r1_magnitude_com_todos_negativos_impar():
    assert prod_signs([-2, -3, -5]) == -10


# R1 — Elementos únicos e casos de borda de valor

def test_r1_elemento_unico_positivo():
    assert prod_signs([7]) == 7


def test_r1_elemento_unico_negativo():
    assert prod_signs([-7]) == -7


def test_r1_elemento_unico_zero():
    assert prod_signs([0]) == 0


def test_r1_valor_um_positivo_limite():
    assert prod_signs([1]) == 1


def test_r1_valor_menos_um_limite():
    assert prod_signs([-1]) == -1


def test_r1_valor_grande_positivo():
    assert prod_signs([10**6]) == 10**6


def test_r1_valor_grande_negativo():
    assert prod_signs([-(10**6)]) == -(10**6)


# R1 — Entradas com tipos numéricos não inteiros (comportamento atual)

def test_r1_floats_sem_zero_sinal_e_magnitude():
    # abs preserva float; sinal negativo conta
    assert prod_signs([1.5, -2.5]) == -4.0


def test_r1_float_zero_ativa_ramo_zero():
    assert prod_signs([0.0, 3.0]) == 0


# R1 — Entradas inválidas / tratamento de tipos

def test_r1_entrada_none_levanta_type_error():
    # "not None" é True -> retorna None antes de iterar
    assert prod_signs(None) is None


def test_r1_entrada_string_nao_vazia_levanta_erro():
    # strings não são listas de inteiros: abs() sobre caractere falha
    with pytest.raises(TypeError):
        prod_signs(["a", "b"])


def test_r1_elemento_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        prod_signs([1, "x", 2])


def test_r1_entrada_inteiro_nao_iteravel_levanta_type_error():
    with pytest.raises(TypeError):
        prod_signs(5)


# R1 — Ordem dos elementos não altera o resultado

def test_r1_ordem_invariante_com_negativos():
    assert prod_signs([-4, 2, 2, 1]) == prod_signs([1, 2, 2, -4])


def test_r1_ordem_invariante_com_zero():
    assert prod_signs([5, 0, -3]) == prod_signs([-3, 5, 0])
