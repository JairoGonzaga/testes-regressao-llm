import pytest
from alvo import sort_array


# R1 — Ordenação por quantidade de bits 1 na representação binária (crescente);
#       em caso de empate, ordenar pelo valor decimal (crescente).

def test_r1_exemplo_da_docstring_positivos():
    # Exemplo explícito da docstring
    assert sort_array([1, 5, 2, 3, 4]) == [1, 2, 3, 4, 5]


def test_r1_exemplo_da_docstring_com_zero():
    # Exemplo explícito da docstring
    assert sort_array([1, 0, 2, 3, 4]) == [0, 1, 2, 3, 4]


def test_r1_exemplo_da_docstring_negativos():
    # Exemplo explícito da docstring
    assert sort_array([-2, -3, -4, -5, -6]) == [-6, -5, -4, -3, -2]


def test_r1_ordena_pela_quantidade_de_uns_binarios():
    # Contagem de bits 1: 7(111)=3, 8(1000)=1, 3(11)=2, 5(101)=2, 1(1)=1
    # Ordem por nº de uns: 1 e 8 (1 bit), 3 e 5 (2 bits), 7 (3 bits)
    # Empates resolvidos pelo decimal: 1 < 8 e 3 < 5
    assert sort_array([7, 8, 3, 5, 1]) == [1, 8, 3, 5, 7]


def test_r1_desempate_pelo_valor_decimal():
    # Todos com 2 bits 1: 3(11), 5(101), 6(110), 9(1001)
    # Devem sair em ordem decimal crescente
    assert sort_array([9, 6, 3, 5]) == [3, 5, 6, 9]


def test_r1_mesmo_numero_de_uns_com_tamanhos_binarios_diferentes():
    # 4(100) e 3(11) têm 1 e 2 bits 1 respectivamente; 16(10000) tem 1 bit 1
    # Esperado: 4 e 16 (1 bit, decimal crescente), depois 3 (2 bits)
    assert sort_array([3, 16, 4]) == [4, 16, 3]


def test_r1_lista_vazia():
    # Fronteira: lista vazia retorna lista vazia
    assert sort_array([]) == []


def test_r1_um_unico_elemento():
    # Fronteira: um elemento permanece inalterado
    assert sort_array([42]) == [42]


def test_r1_elementos_repetidos_sao_mantidos():
    # Repetições devem ser preservadas na ordenação
    assert sort_array([3, 1, 3, 1]) == [1, 1, 3, 3]


def test_r1_saida_e_permutacao_da_entrada():
    # A saída deve conter exatamente os mesmos elementos da entrada
    entrada = [13, 7, 0, 255, 2, 2, 1024]
    resultado = sort_array(entrada)
    assert sorted(resultado) == sorted(entrada)
    assert len(resultado) == len(entrada)


def test_r1_zero_tem_zero_uns_e_vem_primeiro():
    # 0 tem nenhum bit 1, deve ser o primeiro
    assert sort_array([1, 2, 0]) == [0, 1, 2]


def test_r1_potencias_de_dois_tem_um_bit_um():
    # 1, 2, 4, 8, 16 têm exatamente um bit 1; ordem decimal crescente
    assert sort_array([16, 2, 8, 1, 4]) == [1, 2, 4, 8, 16]


def test_r1_negativos_ordenam_pela_representacao_binaria_definida_na_docstring():
    # Exemplo da docstring com negativos: resultado esperado é ordem decimal crescente
    assert sort_array([-1, -6, -2]) == [-6, -2, -1]
