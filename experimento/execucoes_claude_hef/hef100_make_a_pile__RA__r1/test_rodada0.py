import pytest
from alvo import make_a_pile


# R1 — Primeiro nível tem n pedras; os níveis seguintes seguem o padrão
# de números ímpares (n ímpar) ou pares (n par), com passo 2.


def test_r1_exemplo_da_docstring_n3():
    assert make_a_pile(3) == [3, 5, 7]


def test_r1_n_um_produz_um_nivel():
    assert make_a_pile(1) == [1]


def test_r1_n_dois_produz_dois_niveis_pares():
    assert make_a_pile(2) == [2, 4]


def test_r1_n_quatro_produz_niveis_pares():
    assert make_a_pile(4) == [4, 6, 8, 10]


def test_r1_n_cinco_produz_niveis_impares():
    assert make_a_pile(5) == [5, 7, 9, 11, 13]


def test_r1_primeiro_nivel_sempre_igual_a_n():
    for n in range(1, 20):
        assert make_a_pile(n)[0] == n


def test_r1_quantidade_de_niveis_igual_a_n():
    for n in range(1, 20):
        assert len(make_a_pile(n)) == n


def test_r1_passo_entre_niveis_e_sempre_dois():
    for n in range(1, 20):
        result = make_a_pile(n)
        for i in range(1, len(result)):
            assert result[i] - result[i - 1] == 2


def test_r1_paridade_dos_niveis_acompanha_n():
    # n ímpar -> todos os níveis ímpares; n par -> todos pares
    for n in range(1, 20):
        result = make_a_pile(n)
        if n % 2 == 1:
            assert all(x % 2 == 1 for x in result)
        else:
            assert all(x % 2 == 0 for x in result)


def test_r1_retorno_e_lista():
    assert isinstance(make_a_pile(3), list)


def test_r1_formula_do_elemento_i():
    # elemento de índice i (nível i+1) == n + 2*i
    for n in range(1, 20):
        result = make_a_pile(n)
        for i, value in enumerate(result):
            assert value == n + 2 * i


# Valores-limite: lado da comparação n ímpar/par (n % 2) e laço range(n)

def test_r1_limite_inferior_n_zero_retorna_lista_vazia():
    assert make_a_pile(0) == []


def test_r1_limite_menos_um_fronteira_de_laco_impar():
    # n=1 é o menor caso ímpar com um único nível
    assert make_a_pile(1) == [1]


def test_r1_limite_dois_fronteira_de_paridade():
    # n=2 é o menor caso par com mais de um nível
    assert make_a_pile(2) == [2, 4]


def test_r1_valores_grandes_mantem_padrao():
    result = make_a_pile(100)
    assert len(result) == 100
    assert result[0] == 100
    assert result[-1] == 100 + 2 * 99
    assert result[-1] == 298


# Entradas negativas: o código usa range(n), que para n negativo resulta em lista vazia

def test_r1_entrada_negativa_retorna_lista_vazia():
    assert make_a_pile(-1) == []
    assert make_a_pile(-5) == []


# Entradas não inteiras: o comportamento atual é fixado como ele é

def test_r1_float_inteiro_levanta_type_error_em_range():
    with pytest.raises(TypeError):
        make_a_pile(3.0)


def test_r1_float_fracionario_levanta_type_error_em_range():
    with pytest.raises(TypeError):
        make_a_pile(2.5)


def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        make_a_pile(None)


def test_r1_string_levanta_type_error():
    with pytest.raises(TypeError):
        make_a_pile("3")


def test_r1_bool_true_equivale_a_um():
    # bool é subclasse de int: True se comporta como 1
    assert make_a_pile(True) == [1]


def test_r1_bool_false_equivale_a_zero():
    assert make_a_pile(False) == []
