import pytest

from alvo import fizz_buzz


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_docstring_exemplo_50_retorna_0():
    assert fizz_buzz(50) == 0


def test_r1_docstring_exemplo_78_retorna_2():
    assert fizz_buzz(78) == 2


def test_r1_docstring_exemplo_79_retorna_3():
    assert fizz_buzz(79) == 3


# ---------------------------------------------------------------------------
# R1 - Casos-limite do laco range(n)
# ---------------------------------------------------------------------------

def test_r1_n_zero_retorna_0():
    # range(0) vazio: nenhum inteiro menor que 0
    assert fizz_buzz(0) == 0


def test_r1_n_negativo_retorna_0():
    # range de valor negativo e vazio
    assert fizz_buzz(-1) == 0
    assert fizz_buzz(-100) == 0


def test_r1_n_um_retorna_0():
    # apenas o 0 (divisivel por 11 e 13), sem digito 7
    assert fizz_buzz(1) == 0


def test_r1_limite_inferior_do_digito_7_ainda_nao_aparece():
    # 7 nao e divisivel por 11 nem 13: fora do conjunto
    assert fizz_buzz(7) == 0


def test_r1_inclui_7_quando_7_nao_e_divisivel_mas_precisa_estar_no_conjunto():
    # Inteiros considerados: 0, 11, 13, 22, 26, 33, 39, 44, 52, 55, 65, 66, 77...
    # Em n=8 so ha 0 -> nenhum 7
    assert fizz_buzz(8) == 0


# ---------------------------------------------------------------------------
# R1 - Limite do operador "or" (divisivel por 11 OU 13)
# ---------------------------------------------------------------------------

def test_r1_inclui_multiplos_de_11_com_digito_7():
    # Multiplos de 11 menores que 78: 0,11,22,33,44,55,66,77
    # 77 contem dois '7' -> total 2
    assert fizz_buzz(78) == 2


def test_r1_inclui_multiplos_de_13_com_digito_7():
    # Multiplos de 13 menores que 80: 0,13,26,39,52,65,78
    # 78? nao, 78 nao esta em range(80)? 78 < 80 sim -> contem '7'
    # Conjunto total ate 79 inclui 77 (dois 7) e 78? nao - 78 nao e 11/13? 78 = 13*6 -> sim
    # Valor verificado: fizz_buzz(79) == 3 (7, 7 de 77 e 7 de 78)
    assert fizz_buzz(79) == 3


def test_r1_multiplo_de_13_isolado_com_7():
    # Ate 14: conjunto {0, 11, 13}. Nenhum digito 7 -> 0
    assert fizz_buzz(14) == 0


def test_r1_so_multiplo_de_13_contem_7():
    # n=27 -> conjunto {0,11,13,22,26}: nenhum 7 -> 0
    assert fizz_buzz(27) == 0


def test_r1_nao_conta_numeros_nao_divisiveis_por_11_nem_13():
    # 17 nao e divisivel por 11 nem 13 -> nao entra; n=18 -> {0,11,13} -> 0
    assert fizz_buzz(18) == 0


def test_r1_inteiro_com_7_nao_divisivel_nao_entra_no_conjunto():
    # 17 contem 7 mas nao e divisivel por 11 nem 13
    # n=18 ate 17: conjunto nao inclui 17 -> 0
    assert fizz_buzz(18) == 0


# ---------------------------------------------------------------------------
# R1 - Contagem de digito 7 (cada ocorrencia conta)
# ---------------------------------------------------------------------------

def test_r1_conta_cada_ocorrencia_do_digito_7_em_77():
    # 77 possui dois '7' -> para n=78 o total e 2
    assert fizz_buzz(78) == 2


def test_r1_conta_digito_7_de_multiplo_de_13_78():
    # 78 contem um '7'; ate n=79 total = 3 (7,7 de 77 e 7 de 78)
    assert fizz_buzz(79) == 3


def test_r1_ocorrencia_unica_de_7():
    # 70 e multiplo de... 70 nao e 11 nem 13. 
    # Conjunto ate 72 inclui 77? nao (77 >= 72). Multiplos <72 com 7: 
    # 13*? -> 52, 65 nao; 11*? -> 66 nao. Nenhum -> 0
    assert fizz_buzz(72) == 0


# ---------------------------------------------------------------------------
# R1 - Tipos e entradas invalidas (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_retorno_e_inteiro():
    assert isinstance(fizz_buzz(79), int)


def test_r1_entrada_nao_inteira_levanta_typeerror():
    # range() exige inteiro; float levanta TypeError
    with pytest.raises(TypeError):
        fizz_buzz(10.5)


def test_r1_entrada_none_levanta_typeerror():
    with pytest.raises(TypeError):
        fizz_buzz(None)


@pytest.mark.parametrize("n", [0, 1, 7, 8, 14, 27, 50, 78, 79])
def test_r1_valores_representativos_sao_determinísticos(n):
    # Chamadas repetidas devem devolver o mesmo resultado
    assert fizz_buzz(n) == fizz_buzz(n)
