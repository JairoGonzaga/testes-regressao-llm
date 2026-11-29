import pytest
from alvo import find_closest_elements


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_par_proximo_com_valor_decimal():
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.2]) == (2.0, 2.2)


def test_r1_docstring_exemplo_valores_repetidos_retorna_par_identico():
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0]) == (2.0, 2.0)


# ---------------------------------------------------------------------------
# R1 — Ordem de retorno: sempre (menor, maior), via sorted()
# ---------------------------------------------------------------------------

def test_r1_retorno_ordenado_quando_menor_aparece_depois():
    # Par mais próximo é (2.0, 2.2), mas 2.2 vem antes de 2.0 na lista
    assert find_closest_elements([2.2, 2.0, 10.0]) == (2.0, 2.2)


def test_r1_retorno_ordenado_quando_maior_aparece_antes():
    assert find_closest_elements([5.0, 1.0, 5.5]) == (5.0, 5.5)


def test_r1_retorno_e_tupla():
    resultado = find_closest_elements([1.0, 1.5])
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2


def test_r1_retorno_menor_primeiro_com_valores_negativos():
    assert find_closest_elements([-3.0, -1.0, -2.5]) == (-3.0, -2.5)


def test_r1_retorno_menor_primeiro_com_zero_e_negativo():
    assert find_closest_elements([0.0, -0.1, 4.0]) == (-0.1, 0.0)


# ---------------------------------------------------------------------------
# R1 — Seleção do par de menor distância absoluta
# ---------------------------------------------------------------------------



def test_r1_usa_valor_absoluto_na_distancia():
    # Ordem invertida na lista não deve alterar o resultado
    assert find_closest_elements([3.0, 1.0, 10.0]) == (1.0, 3.0)


def test_r1_distancia_grande_em_lista_pequena_retorna_par_valido():
    assert find_closest_elements([0.0, 100.0]) == (0.0, 100.0)


# ---------------------------------------------------------------------------
# R1 — Empates: o primeiro par encontrado com distância mínima é mantido
# (comparação estrita `new_distance < distance`)
# ---------------------------------------------------------------------------

def test_r1_empate_de_distancia_mantem_primeiro_par_encontrado():
    # (1,2) e (3,4) têm distância 1; a iteração pelo índice encontra (1,2) primeiro
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0]) == (1.0, 2.0)


def test_r1_empate_de_distancia_nao_substitui_par_anterior():
    # Distâncias iguais a 0.5 em pares distintos; o primeiro deve permanecer
    assert find_closest_elements([10.0, 10.5, 20.0, 20.5]) == (10.0, 10.5)


# ---------------------------------------------------------------------------
# R1 — Valores repetidos e distância zero (limite inferior da distância)
# ---------------------------------------------------------------------------

def test_r1_valores_repetidos_distancia_zero_retorna_duplicata():
    assert find_closest_elements([7.0, 3.0, 7.0, 9.0]) == (7.0, 7.0)


def test_r1_todos_valores_iguais_retorna_par_identico():
    assert find_closest_elements([4.0, 4.0, 4.0]) == (4.0, 4.0)


def test_r1_dois_elementos_iguais_retorna_par_identico():
    assert find_closest_elements([2.5, 2.5]) == (2.5, 2.5)


# ---------------------------------------------------------------------------
# R1 — Limite mínimo de entrada (lista com exatamente dois elementos)
# ---------------------------------------------------------------------------

def test_r1_lista_com_dois_elementos_distintos_ordenados():
    assert find_closest_elements([5.0, 1.0]) == (1.0, 5.0)


def test_r1_lista_com_dois_elementos_ja_ordenados():
    assert find_closest_elements([1.0, 5.0]) == (1.0, 5.0)


# ---------------------------------------------------------------------------
# R1 — Entradas com inteiros e floats misturados
# ---------------------------------------------------------------------------

def test_r1_aceita_inteiros_e_retorna_valores_originais():
    assert find_closest_elements([1, 5, 3]) == (1, 3)


def test_r1_mistura_int_e_float_mantem_tipos_no_retorno():
    resultado = find_closest_elements([1, 1.5, 9])
    assert resultado == (1, 1.5)
    assert isinstance(resultado[0], int)
    assert isinstance(resultado[1], float)


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas (comportamento atual: sem validação explícita)
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_retorna_none():
    # Sem elementos, o laço não executa e closest_pair permanece None
    assert find_closest_elements([]) is None


def test_r1_lista_com_um_elemento_retorna_none():
    # Nenhum par com idx != idx2 é formado
    assert find_closest_elements([3.0]) is None


def test_r1_nao_lista_levanta_type_error():
    with pytest.raises(TypeError):
        find_closest_elements(None)


def test_r1_elemento_nao_numerico_levanta_type_error():
    with pytest.raises(TypeError):
        find_closest_elements([1.0, "dois", 3.0])
