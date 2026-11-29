import pytest

from alvo import pairs_sum_to_zero


# R1 — Retorna True se existirem dois elementos distintos (por posição) que somam zero;
# False caso contrário.


# ---------- Exemplos da docstring ----------

def test_r1_exemplo_docstring_sem_par_com_zero_isolado():
    assert pairs_sum_to_zero([1, 3, 5, 0]) is False


def test_r1_exemplo_docstring_duplicata_sem_soma_zero():
    assert pairs_sum_to_zero([1, 3, -2, 1]) is False


def test_r1_exemplo_docstring_todos_positivos():
    assert pairs_sum_to_zero([1, 2, 3, 7]) is False


def test_r1_exemplo_docstring_par_existente_no_meio():
    assert pairs_sum_to_zero([2, 4, -5, 3, 5, 7]) is True


def test_r1_exemplo_docstring_lista_unitaria():
    assert pairs_sum_to_zero([1]) is False


# ---------- Caminhos do código ----------

# Caminho: lista vazia -> laço externo não executa -> retorna False
def test_r1_lista_vazia_retorna_false():
    assert pairs_sum_to_zero([]) is False


# Caminho: primeiro laço encontra par já no primeiro elemento (j = 1)
def test_r1_par_nas_duas_primeiras_posicoes_retorna_true():
    assert pairs_sum_to_zero([3, -3]) is True


# Caminho: par formado pelo último elemento com um anterior (j no fim da lista)
def test_r1_par_com_ultimo_elemento_retorna_true():
    assert pairs_sum_to_zero([1, 2, 3, -3]) is True


# Caminho: par formado pelo primeiro elemento com o último
def test_r1_par_primeiro_com_ultimo_retorna_true():
    assert pairs_sum_to_zero([-7, 1, 2, 7]) is True


# Caminho: par formado por elementos do meio da lista
def test_r1_par_no_meio_da_lista_retorna_true():
    assert pairs_sum_to_zero([9, 4, -4, 8]) is True


# Caminho: laço interno nunca encontra soma zero para nenhum i -> False
def test_r1_nenhum_par_soma_zero_retorna_false():
    assert pairs_sum_to_zero([1, 2, 4, 8]) is False


# Caminho: a condição l1 + l[j] == 0 é avaliada e falha em todas as combinações
def test_r1_somas_proximas_de_zero_sem_zero_exato_retorna_false():
    assert pairs_sum_to_zero([1, -2, 3, -4]) is False


# ---------- Valores-limite da comparação == 0 ----------

# Limite: soma exatamente 0 -> True
def test_r1_limite_soma_exatamente_zero_retorna_true():
    assert pairs_sum_to_zero([5, -5]) is True


# Limite: soma 1 (logo acima de zero) -> False
def test_r1_limite_soma_um_acima_de_zero_retorna_false():
    assert pairs_sum_to_zero([5, -4]) is False


# Limite: soma -1 (logo abaixo de zero) -> False
def test_r1_limite_soma_um_abaixo_de_zero_retorna_false():
    assert pairs_sum_to_zero([-5, 4]) is False


# Limite: par de zeros (0 + 0 == 0) com elementos distintos por posição -> True
def test_r1_limite_dois_zeros_retorna_true():
    assert pairs_sum_to_zero([0, 0]) is True


# Limite: um único zero não forma par consigo mesmo -> False
def test_r1_limite_zero_unico_retorna_false():
    assert pairs_sum_to_zero([0]) is False


# Limite: zero isolado com outros valores não nulos -> False
def test_r1_limite_zero_sem_par_retorna_false():
    assert pairs_sum_to_zero([0, 1, 2]) is False


# Limite: zero com um oposto ao lado (0 + 0 não existe, mas 0 com outro 0 sim)
def test_r1_limite_zero_com_negativo_sem_zero_retorna_false():
    assert pairs_sum_to_zero([0, -1]) is False


# ---------- Distinção de elementos ("distinct" = posições diferentes) ----------

# O mesmo elemento não pode ser usado duas vezes: [0] não forma par consigo mesmo
def test_r1_elemento_nao_pareia_consigo_mesmo_retorna_false():
    assert pairs_sum_to_zero([0]) is False


# Valores iguais em posições diferentes podem formar par quando a soma é zero
def test_r1_valores_iguais_em_posicoes_distintas_retorna_true_se_soma_zero():
    assert pairs_sum_to_zero([0, 0, 1]) is True


# Duplicatas que não somam zero -> False
def test_r1_duplicatas_sem_soma_zero_retorna_false():
    assert pairs_sum_to_zero([2, 2, 2]) is False


# ---------- Ordem e posição ----------

# Par funciona independentemente da ordem (negativo antes do positivo)
def test_r1_ordem_negativo_antes_do_positivo_retorna_true():
    assert pairs_sum_to_zero([-3, 3]) is True


# Par funciona com positivo antes do negativo
def test_r1_ordem_positivo_antes_do_negativo_retorna_true():
    assert pairs_sum_to_zero([3, -3]) is True


# Lista com muitos elementos e par apenas no final
def test_r1_par_apenas_no_final_de_lista_longa_retorna_true():
    assert pairs_sum_to_zero([1, 2, 4, 8, 16, 32, -16]) is True


# ---------- Tipos de entrada ----------

# Inteiros grandes
def test_r1_inteiros_grandes_com_soma_zero_retorna_true():
    assert pairs_sum_to_zero([10**12, -(10**12)]) is True


# Inteiros grandes sem soma zero
def test_r1_inteiros_grandes_sem_soma_zero_retorna_false():
    assert pairs_sum_to_zero([10**12, -(10**12) + 1]) is False


# Lista com apenas negativos -> False
def test_r1_somente_negativos_retorna_false():
    assert pairs_sum_to_zero([-1, -2, -3]) is False


# Lista com apenas positivos -> False
def test_r1_somente_positivos_retorna_false():
    assert pairs_sum_to_zero([1, 2, 3]) is False


# Retorno é estritamente booleano
def test_r1_retorno_e_booleano_true():
    assert type(pairs_sum_to_zero([1, -1])) is bool


def test_r1_retorno_e_booleano_false():
    assert type(pairs_sum_to_zero([1, 2])) is bool


# ---------- Entradas inválidas ----------

# None: iterar sobre None levanta TypeError no enumerate
def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        pairs_sum_to_zero(None)


# Inteiro não iterável -> TypeError
def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        pairs_sum_to_zero(5)


# String: elementos são str, e "a" + "b" não é igual a 0 -> False (sem erro na soma de str)
def test_r1_entrada_string_sem_erro_retorna_false():
    assert pairs_sum_to_zero("ab") is False


# Lista com tipos mistos que causam TypeError na soma (int + str)
def test_r1_entrada_mista_int_str_levanta_type_error():
    with pytest.raises(TypeError):
        pairs_sum_to_zero([1, "a"])
