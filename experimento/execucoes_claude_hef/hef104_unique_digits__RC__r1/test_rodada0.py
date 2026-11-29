"""Testes de regressão para unique_digits.

Fixam o comportamento atual da função: retorna, em ordem crescente, os
elementos da lista cujos dígitos são todos ímpares.
"""
import pytest

from alvo import unique_digits


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_1():
    assert unique_digits([15, 33, 1422, 1]) == [1, 15, 33]


def test_r1_exemplo_docstring_2():
    assert unique_digits([152, 323, 1422, 10]) == []


# ---------------------------------------------------------------------------
# R1 — Caminhos do laço e do all(): lista vazia, elemento único, ordenação
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_lista_vazia():
    assert unique_digits([]) == []


def test_r1_um_elemento_todos_impares_retorna_elemento():
    assert unique_digits([7]) == [7]


def test_r1_um_elemento_com_digito_par_retorna_vazio():
    assert unique_digits([2]) == []


def test_r1_nenhum_elemento_valido_retorna_vazio():
    assert unique_digits([2, 4, 6, 8]) == []


def test_r1_todos_elementos_validos_sao_retornados():
    assert unique_digits([1, 3, 5, 7, 9]) == [1, 3, 5, 7, 9]


def test_r1_resultado_e_ordenado_crescente_mesmo_com_entrada_desordenada():
    assert unique_digits([33, 1, 15]) == [1, 15, 33]


def test_r1_ordenacao_e_numerica_nao_lexicografica():
    # Lexicograficamente "10" < "9", mas numericamente 9 < 11 (ambos ímpares no
    # caso de 11); aqui garantimos ordem numérica com ímpares de tamanhos diferentes.
    assert unique_digits([111, 9, 1]) == [1, 9, 111]


def test_r1_elementos_duplicados_sao_mantidos():
    assert unique_digits([3, 3, 1, 1]) == [1, 1, 3, 3]


def test_r1_elemento_que_e_par_nao_afeta_os_demais():
    assert unique_digits([13, 14, 15]) == [13, 15]


# ---------------------------------------------------------------------------
# R1 — Valores-limite de dígitos: cada dígito de 0 a 9 (ímpar x par)
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("digito", [1, 3, 5, 7, 9])
def test_r1_digito_impar_isolado_e_aceito(digito):
    assert unique_digits([digito]) == [digito]


@pytest.mark.parametrize("digito", [0, 2, 4, 6, 8])
def test_r1_digito_par_isolado_e_rejeitado(digito):
    assert unique_digits([digito]) == []


@pytest.mark.parametrize("valor", [10, 20, 100, 1000])
def test_r1_zero_como_digito_par_rejeita_numero(valor):
    # Limite entre ímpar (1) e par (0) na posição de dezenas/centenas.
    assert unique_digits([valor]) == []


@pytest.mark.parametrize("valor", [11, 19, 91, 999])
def test_r1_limite_todos_digitos_impares_aceita_numero(valor):
    assert unique_digits([valor]) == [valor]


@pytest.mark.parametrize("valor", [1, 9, 11, 99, 111])
def test_r1_limite_superior_9_e_inferior_1_sao_aceitos(valor):
    assert unique_digits([valor]) == [valor]


@pytest.mark.parametrize("valor", [12, 21, 101, 1421])
def test_r1_digito_par_em_qualquer_posicao_rejeita_numero(valor):
    assert unique_digits([valor]) == []


# ---------------------------------------------------------------------------
# R1 — Posição do dígito par: início, meio, fim
# ---------------------------------------------------------------------------

def test_r1_digito_par_no_inicio_rejeita():
    assert unique_digits([211]) == []


def test_r1_digito_par_no_meio_rejeita():
    assert unique_digits([131]) == [131]  # controle: tudo ímpar
    assert unique_digits([141]) == []     # par no meio


def test_r1_digito_par_no_fim_rejeita():
    assert unique_digits([113]) == [113]  # controle
    assert unique_digits([112]) == []     # par no fim


# ---------------------------------------------------------------------------
# R1 — Números grandes
# ---------------------------------------------------------------------------

def test_r1_numero_grande_todos_impares_e_aceito():
    assert unique_digits([13579135791357913579]) == [13579135791357913579]


def test_r1_numero_grande_com_um_par_e_rejeitado():
    assert unique_digits([13579135791357913570]) == []


# ---------------------------------------------------------------------------
# Entradas inválidas / comportamento fora da especificação (fixado como está)
# ---------------------------------------------------------------------------

def test_r1_entrada_nao_lista_levanta_erro_de_iteracao():
    # O código itera sobre x; um inteiro não é iterável.
    with pytest.raises(TypeError):
        unique_digits(15)


def test_r1_zero_nao_e_positivo_mas_e_tratado_como_par():
    # 0 não é positivo (fora da especificação), mas o código rejeita por ser par.
    assert unique_digits([0]) == []
    assert unique_digits([0, 1]) == [1]


def test_r1_negativo_tem_sinal_nao_numerico_e_levanta_erro():
    # str(-3) == "-3" e int("-") levanta ValueError.
    with pytest.raises(ValueError):
        unique_digits([-3])


def test_r1_elemento_nao_inteiro_levanta_erro():
    # str(1.5) == "1.5" e int(".") levanta ValueError.
    with pytest.raises(ValueError):
        unique_digits([1.5])
