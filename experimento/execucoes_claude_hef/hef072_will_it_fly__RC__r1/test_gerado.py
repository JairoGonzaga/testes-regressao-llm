import pytest
from alvo import will_it_fly


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_desbalanceado_dentro_do_peso_retorna_false():
    # 1+2 = 3 <= 5, mas a lista não é palíndroma
    assert will_it_fly([1, 2], 5) is False


def test_r1_exemplo_palindromo_acima_do_peso_retorna_false():
    # Palíndromo, mas 3+2+3 = 8 > 1
    assert will_it_fly([3, 2, 3], 1) is False


def test_r1_exemplo_palindromo_dentro_do_peso_retorna_true():
    # Palíndromo e 3+2+3 = 8 <= 9
    assert will_it_fly([3, 2, 3], 9) is True


def test_r1_exemplo_elemento_unico_dentro_do_peso_retorna_true():
    # Um elemento é palíndromo e 3 <= 5
    assert will_it_fly([3], 5) is True


# ---------------------------------------------------------------------------
# R1 - Caminho do teste de peso (if sum(q) > w)
# ---------------------------------------------------------------------------

def test_r1_soma_maior_que_peso_retorna_false_mesmo_sendo_palindromo():
    assert will_it_fly([5, 5], 9) is False  # soma 10 > 9


def test_r1_soma_igual_ao_peso_nao_reprova_por_peso():
    # Limite: sum(q) == w não deve ser reprovado (condição usa '>')
    assert will_it_fly([3, 2, 3], 8) is True


def test_r1_soma_uma_unidade_acima_do_peso_retorna_false():
    # Limite: sum(q) == w + 1
    assert will_it_fly([3, 2, 3], 7) is False


def test_r1_soma_uma_unidade_abaixo_do_peso_retorna_true():
    # Limite: sum(q) == w - 1
    assert will_it_fly([3, 2, 3], 9) is True


def test_r1_soma_zero_com_peso_zero_palindromo_retorna_true():
    # Limite: sum(q) == 0 == w
    assert will_it_fly([0, 0, 0], 0) is True


def test_r1_soma_positiva_com_peso_zero_retorna_false():
    assert will_it_fly([1], 0) is False


def test_r1_soma_negativa_menor_que_peso_negativo_retorna_false():
    # sum = -4 > -5 -> reprovado por peso
    assert will_it_fly([-2, -2], -5) is False


def test_r1_soma_negativa_igual_ao_peso_negativo_nao_reprova_por_peso():
    # sum = -4 == -4 -> não reprovado por peso
    assert will_it_fly([-2, -2], -4) is True


def test_r1_soma_negativa_acima_do_peso_negativo_retorna_false():
    # sum = -4 > -6 -> reprovado
    assert will_it_fly([-2, -2], -6) is False


# ---------------------------------------------------------------------------
# R1 - Caminho do teste de palíndromo (while i < j / q[i] != q[j])
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_com_peso_nao_negativo_retorna_true():
    # Sem iterações do laço; sum([]) = 0 <= w
    assert will_it_fly([], 0) is True
    assert will_it_fly([], 10) is True


def test_r1_lista_vazia_com_peso_negativo_retorna_false():
    # sum([]) = 0 > -1 -> reprovado por peso
    assert will_it_fly([], -1) is False


def test_r1_dois_elementos_iguais_palindromo_retorna_true():
    assert will_it_fly([4, 4], 8) is True


def test_r1_dois_elementos_diferentes_retorna_false():
    assert will_it_fly([4, 5], 100) is False


def test_r1_palindromo_par_com_pares_internos_iguais_retorna_true():
    assert will_it_fly([1, 2, 2, 1], 10) is True


def test_r1_palindromo_par_com_par_externo_diferente_retorna_false():
    assert will_it_fly([1, 2, 2, 3], 100) is False




def test_r1_diferenca_no_penultimo_par_retorna_false():
    assert will_it_fly([1, 2, 3, 4, 2, 1], 100) is False


def test_r1_palindromo_impar_com_miolo_arbitrario_retorna_true():
    # Elemento central não é comparado consigo mesmo
    assert will_it_fly([1, 9, 1], 100) is True


def test_r1_palindromo_longo_retorna_true():
    lista = [1, 2, 3, 4, 5, 4, 3, 2, 1]
    assert will_it_fly(lista, 100) is True


def test_r1_palindromo_longo_com_uma_quebra_retorna_false():
    lista = [1, 2, 3, 4, 5, 4, 3, 2, 2]
    assert will_it_fly(lista, 100) is False


def test_r1_elementos_iguais_com_extremos_diferentes_retorna_false():
    # Lista não palíndroma mesmo com todos os elementos iguais no miolo
    assert will_it_fly([7, 7, 7, 8], 100) is False


def test_r1_palindromo_com_zeros_retorna_true():
    assert will_it_fly([0, 0], 0) is True


def test_r1_palindromo_com_negativos_retorna_true_se_peso_permitir():
    # sum = -6 <= -5? não. Usa peso -6 para aceitar
    assert will_it_fly([-3, -3], -6) is True


def test_r1_palindromo_com_negativos_acima_do_peso_retorna_false():
    assert will_it_fly([-3, -3], -7) is False


# ---------------------------------------------------------------------------
# R1 - Precedência: peso reprova antes da checagem de palíndromo
# ---------------------------------------------------------------------------

def test_r1_peso_excedido_com_nao_palindromo_retorna_false():
    # Ambos os critérios falham; resultado é False
    assert will_it_fly([1, 2], 2) is False


def test_r1_peso_excedido_nao_depende_de_palindromo():
    # Palíndromo com soma acima do peso: False
    assert will_it_fly([10, 10], 19) is False


# ---------------------------------------------------------------------------
# R1 - Entradas com tipos não numéricos / inválidas (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_elementos_float_palindromo_retorna_true():
    assert will_it_fly([1.5, 2.0, 1.5], 10) is True


def test_r1_elementos_float_com_soma_acima_do_peso_retorna_false():
    assert will_it_fly([1.5, 2.0, 1.5], 4.9) is False


def test_r1_tupla_palindromo_retorna_true():
    # Código aceita qualquer sequência indexável com sum() e len()
    assert will_it_fly((1, 2, 1), 10) is True


def test_r1_string_nao_numerica_levanta_type_error():
    # sum() sobre strings levanta TypeError
    with pytest.raises(TypeError):
        will_it_fly(["a", "b"], 10)


def test_r1_none_como_q_levanta_type_error():
    with pytest.raises(TypeError):
        will_it_fly(None, 10)


def test_r1_peso_none_levanta_type_error_na_comparacao():
    with pytest.raises(TypeError):
        will_it_fly([1, 1], None)


def test_r1_inteiro_como_q_levanta_type_error():
    with pytest.raises(TypeError):
        will_it_fly(5, 10)


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import will_it_fly


# ---------------------------------------------------------------------------
# R1 - Fronteira do laço de palíndromo (i < j)
# ---------------------------------------------------------------------------

def test_r1_palindromo_impar_de_tres_elementos_com_miolo_diferente_dos_extremos_retorna_true():
    # Exercita o caso em que i == j no meio da lista (elemento central)
    assert will_it_fly([1, 0, 1], 100) is True


def test_r1_palindromo_impar_de_cinco_elementos_retorna_true():
    assert will_it_fly([7, 8, 9, 8, 7], 100) is True


def test_r1_palindromo_impar_de_sete_elementos_retorna_true():
    assert will_it_fly([1, 2, 3, 4, 3, 2, 1], 100) is True


def test_r1_palindromo_par_de_quatro_elementos_retorna_true():
    assert will_it_fly([5, 6, 6, 5], 100) is True


def test_r1_quebra_logo_apos_o_centro_de_palindromo_impar_retorna_false():
    # Central igual a si mesmo, mas o par externo diverge
    assert will_it_fly([1, 2, 9, 3, 1], 100) is False


def test_r1_quebra_no_par_mais_externo_de_lista_impar_retorna_false():
    assert will_it_fly([1, 5, 9, 5, 2], 100) is False


def test_r1_lista_de_um_elemento_com_peso_exato_retorna_true():
    assert will_it_fly([42], 42) is True


def test_r1_lista_de_um_elemento_acima_do_peso_retorna_false():
    assert will_it_fly([42], 41) is False
