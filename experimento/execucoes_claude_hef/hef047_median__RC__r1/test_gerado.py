import pytest

from alvo import median


# R1 — Comportamento descrito na docstring

def test_r1_docstring_exemplo_lista_impar():
    # Exemplo da docstring: lista com número ímpar de elementos retorna o elemento central (int)
    resultado = median([3, 1, 2, 4, 5])
    assert resultado == 3
    assert isinstance(resultado, int)




# R1 — Caminho do ramo ímpar (len(l) % 2 == 1)

def test_r1_impar_um_elemento():
    assert median([7]) == 7


def test_r1_impar_tres_elementos_ordenados():
    assert median([1, 2, 3]) == 2


def test_r1_impar_tres_elementos_desordenados():
    assert median([3, 1, 2]) == 2


def test_r1_impar_cinco_elementos():
    assert median([5, 4, 3, 2, 1]) == 3


def test_r1_impar_retorna_elemento_original_tipo_int():
    resultado = median([10, 30, 20])
    assert resultado == 20
    assert isinstance(resultado, int)


def test_r1_impar_retorna_elemento_original_tipo_float():
    # No ramo ímpar o valor devolvido é o próprio elemento, sem conversão para float
    resultado = median([1.5, 0.5, 2.5])
    assert resultado == 1.5
    assert isinstance(resultado, float)


def test_r1_impar_com_negativos():
    assert median([-3, -1, -2]) == -2


def test_r1_impar_com_duplicados():
    assert median([2, 2, 2]) == 2
    assert median([1, 2, 2, 2, 3]) == 2


def test_r1_impar_valor_mais_baixo_e_mais_alto_nao_sao_mediana():
    assert median([1, 5, 100]) == 5


# R1 — Caminho do ramo par (else, len(l) % 2 == 0)

def test_r1_par_dois_elementos():
    # Média dos dois elementos centrais, sempre float
    resultado = median([1, 3])
    assert resultado == 2.0
    assert isinstance(resultado, float)


def test_r1_par_quatro_elementos():
    assert median([1, 2, 3, 4]) == 2.5


def test_r1_par_quatro_elementos_desordenados():
    assert median([4, 1, 3, 2]) == 2.5


def test_r1_par_resultado_e_float_mesmo_com_inteiros_exatos():
    resultado = median([2, 4])
    assert resultado == 3.0
    assert isinstance(resultado, float)


def test_r1_par_com_negativos():
    assert median([-4, -2]) == -3.0


def test_r1_par_com_negativo_e_positivo_cruzando_zero():
    assert median([-1, 1]) == 0.0


def test_r1_par_com_duplicados_no_centro():
    assert median([1, 2, 2, 3]) == 2.0


def test_r1_par_com_todos_iguais():
    assert median([5, 5, 5, 5]) == 5.0


def test_r1_par_com_fracao_resultante():
    assert median([1, 2]) == 1.5


def test_r1_par_com_floats_de_entrada():
    assert median([0.5, 1.5, 2.5, 3.5]) == 2.0


# R1 — Valores-limite de tamanho (fronteira entre ímpar e par)

def test_r1_limite_tamanho_zero_levanta_indexerror():
    # Lista vazia: len=0 cai no ramo par e tenta acessar l[-1], que não existe
    with pytest.raises(IndexError):
        median([])


def test_r1_limite_tamanho_um_usa_ramo_impar():
    assert median([42]) == 42


def test_r1_limite_tamanho_dois_usa_ramo_par():
    assert median([10, 20]) == 15.0


# R1 — Valores-limite nos índices (l[len//2] e l[len//2 - 1])

def test_r1_indice_central_impar_primeiro_e_ultimo_nao_sao_centro():
    # Com 5 elementos o índice central é 2
    assert median([10, 20, 30, 40, 50]) == 30


def test_r1_indice_central_par_extremos_nao_participam():
    # Com 4 elementos os índices centrais são 1 e 2
    assert median([0, 10, 20, 1000]) == 15.0


# R1 — Ordenação (sorted) e preservação da entrada

def test_r1_nao_modifica_lista_original():
    original = [3, 1, 2]
    median(original)
    assert original == [3, 1, 2]


def test_r1_aceita_tupla_via_sorted_mas_retorna_valor_correto():
    # sorted aceita qualquer iterável; a função não exige list estrito na execução
    assert median((3, 1, 2)) == 2


# R1 — Entradas inválidas (comportamento atual)

def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        median(None)


def test_r1_entrada_com_tipos_misturados_levanta_typeerror():
    # sorted não consegue comparar int com str
    with pytest.raises(TypeError):
        median([1, "2", 3])


def test_r1_entrada_numero_nao_iteravel_levanta_typeerror():
    with pytest.raises(TypeError):
        median(5)
