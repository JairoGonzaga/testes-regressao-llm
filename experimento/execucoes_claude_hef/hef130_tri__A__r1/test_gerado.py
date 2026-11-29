import pytest
from alvo import tri


# R1 — Exemplo da docstring: tri(3) = [1, 3, 2, 8]
def test_r1_exemplo_docstring_n3():
    assert tri(3) == [1, 3, 2, 8]


# R1 — Casos derivados diretamente da definição da docstring
def test_r1_tri_de_2_e_2():
    # tri(2) = 1 + (2 / 2) = 2 (n par)
    assert tri(2)[2] == 2


def test_r1_tri_de_4_e_3():
    # tri(4) = 1 + (4 / 2) = 3 (n par)
    assert tri(4)[4] == 3


def test_r1_tri_de_3_e_8():
    # tri(3) = tri(2) + tri(1) + tri(4) = 2 + 3 + 3 = 8 (n ímpar)
    assert tri(3)[3] == 8


# R1 — Caso base: tri(1) = 3
def test_r1_caso_base_tri_1():
    assert tri(1)[1] == 3


# R1 — Retorna lista com n + 1 elementos (primeiros n + 1 números da sequência)
def test_r1_retorna_lista_com_n_mais_1_elementos():
    assert len(tri(3)) == 4


def test_r1_retorna_lista():
    assert isinstance(tri(5), list)


# R1 — Fronteira: entrada não negativa mínima (n = 0)
def test_r1_fronteira_n_zero_retorna_lista_de_um_elemento():
    resultado = tri(0)
    assert isinstance(resultado, list)
    assert len(resultado) == 1


# R1 — Fronteira: n = 1 retorna dois elementos iniciais
def test_r1_fronteira_n_um_retorna_dois_elementos():
    assert tri(1) == [1, 3] or tri(1)[1] == 3
    assert len(tri(1)) == 2


# R1 — Valores pares seguem a fórmula 1 + n / 2
@pytest.mark.parametrize("n", [2, 4, 6, 8, 10])
def test_r1_valores_pares_seguem_formula(n):
    assert tri(n)[n] == 1 + n / 2


# R1 — Recorrência para valores ímpares: tri(n) = tri(n-1) + tri(n-2) + tri(n+1)
@pytest.mark.parametrize("n", [3, 5, 7])
def test_r1_recorrencia_para_impares(n):
    t = tri(n + 1)
    assert t[n] == t[n - 1] + t[n - 2] + t[n + 1]


# R1 — Entrada inválida: número negativo não é aceito pela especificação
def test_r1_entrada_negativa_nao_definida():
    with pytest.raises(Exception):
        tri(-1)
