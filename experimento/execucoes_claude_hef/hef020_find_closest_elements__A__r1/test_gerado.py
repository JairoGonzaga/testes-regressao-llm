import pytest
from alvo import find_closest_elements


# R1 — Seleciona e retorna dois elementos mais próximos entre si,
# em ordem (menor, maior).

def test_r1_exemplo_docstring_pares_distintos():
    # Exemplo da docstring: 2.0 e 2.2 são os mais próximos (diferença 0.2)
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.2]) == (2.0, 2.2)


def test_r1_exemplo_docstring_valores_repetidos():
    # Exemplo da docstring: dois valores iguais 2.0 são os mais próximos (diferença 0)
    assert find_closest_elements([1.0, 2.0, 3.0, 4.0, 5.0, 2.0]) == (2.0, 2.0)


def test_r1_retorna_ordenado_menor_primeiro_quando_entrada_desordenada():
    # A ordem de retorno deve ser (menor, maior), independente da ordem da entrada
    assert find_closest_elements([2.2, 5.0, 4.0, 2.0, 3.0, 1.0]) == (2.0, 2.2)


def test_r1_retorna_menor_primeiro_com_maior_no_inicio_da_lista():
    # O elemento maior do par aparece antes na lista; o retorno ainda deve ser (menor, maior)
    assert find_closest_elements([2.2, 2.0, 10.0, 20.0]) == (2.0, 2.2)


def test_r1_par_mais_proximo_nao_e_o_par_vizinho_na_lista():
    # Os mais próximos entre si não são adjacentes na lista original
    assert find_closest_elements([1.0, 10.0, 3.0, 20.0, 3.5]) == (3.0, 3.5)


def test_r1_lista_com_exatamente_dois_elementos():
    # Fronteira: lista de comprimento mínimo (dois elementos)
    assert find_closest_elements([7.5, 1.25]) == (1.25, 7.5)


def test_r1_lista_com_dois_elementos_iguais():
    # Fronteira: dois elementos iguais devem retornar o próprio par
    assert find_closest_elements([3.0, 3.0]) == (3.0, 3.0)


def test_r1_numeros_negativos_e_positivos():
    # Os mais próximos podem estar em lados opostos de zero
    assert find_closest_elements([-5.0, -0.5, 4.0, 0.25]) == (-0.5, 0.25)


def test_r1_numeros_negativos_mais_proximos_entre_si():
    assert find_closest_elements([-10.0, -3.0, -2.9, 8.0]) == (-3.0, -2.9)


def test_r1_resultado_e_tupla_de_dois_elementos():
    resultado = find_closest_elements([1.0, 2.0, 3.0])
    assert isinstance(resultado, tuple)
    assert len(resultado) == 2


def test_r1_resultado_satisfaz_ordem_menor_maior_em_varios_casos():
    casos = [
        [1.0, 2.0, 3.0, 4.0, 5.0, 2.2],
        [9.0, 0.1, 0.15, 5.0],
        [-1.0, -1.01, 100.0],
    ]
    for lista in casos:
        menor, maior = find_closest_elements(lista)
        assert menor <= maior


def test_r1_valores_de_retorno_pertencem_a_lista_de_entrada():
    # Os valores retornados devem ser elementos presentes na entrada
    entrada = [1.5, 8.2, 3.3, 3.31, 9.9]
    menor, maior = find_closest_elements(entrada)
    assert menor in entrada
    assert maior in entrada
