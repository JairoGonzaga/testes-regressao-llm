import pytest

from alvo import derivative


# R1 - Derivada de polinômio: retorna [i * xs[i] for i >= 1] (mesma forma de lista)


def test_r1_exemplo_docstring_polinomio_grau_4():
    assert derivative([3, 1, 2, 4, 5]) == [1, 4, 12, 20]


def test_r1_exemplo_docstring_polinomio_grau_2():
    assert derivative([1, 2, 3]) == [2, 6]


def test_r1_retorna_lista():
    assert isinstance(derivative([1, 2, 3]), list)


def test_r1_resultado_tem_um_elemento_a_menos_que_entrada():
    xs = [5, 4, 3, 2, 1]
    assert len(derivative(xs)) == len(xs) - 1


def test_r1_termo_constante_e_descartado():
    assert derivative([7, 3, 2]) == [3, 4]


def test_r1_termo_constante_nao_afeta_resultado():
    assert derivative([0, 3, 2]) == derivative([9, 3, 2])


# R1 - Casos-limite de tamanho (fatiamento [1:] e enumerate)


def test_r1_lista_vazia_retorna_lista_vazia():
    assert derivative([]) == []


def test_r1_lista_com_um_elemento_retorna_lista_vazia():
    assert derivative([5]) == []


def test_r1_lista_com_um_elemento_zero_retorna_lista_vazia():
    assert derivative([0]) == []


def test_r1_lista_com_dois_elementos_retorna_um_elemento():
    assert derivative([4, 3]) == [3]


def test_r1_lista_com_dois_elementos_zero_no_coeficiente_linear():
    assert derivative([4, 0]) == [0]


def test_r1_lista_com_tres_elementos():
    assert derivative([1, 2, 3]) == [2, 6]


# R1 - Valores de coeficientes (zeros, negativos, grandes, floats)


def test_r1_todos_coeficientes_zero():
    assert derivative([0, 0, 0, 0]) == [0, 0, 0]


def test_r1_coeficientes_zero_intercalados():
    assert derivative([1, 0, 2, 0, 3]) == [0, 4, 0, 12]


def test_r1_coeficientes_negativos():
    assert derivative([-1, -2, -3]) == [-2, -6]


def test_r1_coeficientes_mistos_positivos_negativos():
    assert derivative([2, -3, 4, -5]) == [-3, 8, -15]


def test_r1_coeficientes_grandes():
    assert derivative([0, 1000000, 1000000]) == [1000000, 2000000]


def test_r1_coeficientes_float():
    assert derivative([0.5, 1.5, 2.5]) == [1.5, 5.0]


def test_r1_coeficiente_float_com_expoente_zero_mantem_tipo_int_do_indice():
    resultado = derivative([1.0, 2.0, 3.0])
    assert resultado == [2.0, 6.0]


# R1 - Entradas inválidas / tipos não numéricos
# O código não valida entrada: a multiplicação i * x é aplicada diretamente.


def test_r1_entrada_nao_lista_tupla_funciona_como_sequencia():
    assert derivative((3, 1, 2)) == [1, 4]


def test_r1_entrada_com_string_gera_erro_de_tipo():
    with pytest.raises(TypeError):
        derivative(["a", "b"])


def test_r1_entrada_com_none_gera_erro_de_tipo():
    with pytest.raises(TypeError):
        derivative([1, None, 3])


def test_r1_entrada_none_gera_erro_de_tipo():
    with pytest.raises(TypeError):
        derivative(None)


def test_r1_entrada_inteiro_gera_erro_de_tipo():
    with pytest.raises(TypeError):
        derivative(5)
