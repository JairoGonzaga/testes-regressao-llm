import pytest
from alvo import factorize


# R1 — Retorna a lista dos fatores primos do inteiro, em ordem crescente,
# com cada fator repetido conforme sua multiplicidade na fatoração, e o
# produto de todos os fatores deve ser igual ao número de entrada.


def test_r1_exemplo_docstring_8_retorna_tres_dois():
    assert factorize(8) == [2, 2, 2]


def test_r1_exemplo_docstring_25_retorna_dois_cincos():
    assert factorize(25) == [5, 5]


def test_r1_exemplo_docstring_70_retorna_fatores_distintos_em_ordem():
    assert factorize(70) == [2, 5, 7]


def test_r1_resultado_em_ordem_crescente():
    resultado = factorize(360)
    assert resultado == sorted(resultado)


def test_r1_todos_os_elementos_sao_primos():
    def eh_primo(p):
        if p < 2:
            return False
        return all(p % d != 0 for d in range(2, int(p ** 0.5) + 1))

    resultado = factorize(360)
    assert all(eh_primo(f) for f in resultado)


def test_r1_produto_dos_fatores_igual_a_entrada():
    for n in [2, 8, 25, 70, 360, 1001, 9973]:
        resultado = factorize(n)
        produto = 1
        for f in resultado:
            produto *= f
        assert produto == n


def test_r1_multiplicidade_respeitada():
    # 360 = 2^3 * 3^2 * 5
    assert factorize(360) == [2, 2, 2, 3, 3, 5]


def test_r1_primo_retorna_lista_com_ele_mesmo():
    assert factorize(13) == [13]


def test_r1_potencia_de_primo_repete_fator():
    assert factorize(81) == [3, 3, 3, 3]


def test_r1_fronteira_entrada_2_menor_primo():
    assert factorize(2) == [2]


def test_r1_fronteira_entrada_3_primo_impar():
    assert factorize(3) == [3]
