import pytest
from alvo import derivative


# R1 — Derivada de polinômio com coeficientes em ordem crescente de grau
# xs[0] + xs[1]*x + xs[2]*x^2 + ... -> [xs[1], 2*xs[2], 3*xs[3], ...]

def test_r1_exemplo_docstring_cinco_coeficientes():
    assert derivative([3, 1, 2, 4, 5]) == [1, 4, 12, 20]


def test_r1_exemplo_docstring_tres_coeficientes():
    assert derivative([1, 2, 3]) == [2, 6]


def test_r1_mesmo_formato_de_saida_lista():
    resultado = derivative([1, 2, 3])
    assert isinstance(resultado, list)


def test_r1_termo_constante_desaparece():
    # A constante xs[0] não contribui para a derivada
    assert derivative([7, 3]) == [3]


def test_r1_coeficientes_zero_geram_zero():
    assert derivative([0, 0, 0]) == [0, 0]


def test_r1_coeficientes_negativos():
    assert derivative([0, -1, -2, -3]) == [-1, -4, -9]


def test_r1_coeficientes_multiplicados_pelo_expoente():
    # d/dx (5 + 6x + 7x^2 + 8x^3) = 6 + 14x + 24x^2
    assert derivative([5, 6, 7, 8]) == [6, 14, 24]


# R1 — Valores-limite

def test_r1_limite_lista_apenas_constante_retorna_lista_vazia():
    # Polinômio constante: derivada é zero, sem termos restantes
    assert derivative([5]) == []


def test_r1_limite_lista_vazia_retorna_lista_vazia():
    assert derivative([]) == []


def test_r1_limite_dois_coeficientes_produz_um_termo():
    assert derivative([4, 9]) == [9]


def test_r1_limite_coeficientes_grandes():
    assert derivative([0, 1000000, 2000000]) == [1000000, 4000000]
