import pytest
from alvo import smallest_change


# R1 — Número mínimo de trocas para tornar o array palindrômico
# Exemplos da docstring


def test_r1_exemplo_docstring_quatro_trocas():
    assert smallest_change([1, 2, 3, 5, 4, 7, 9, 6]) == 4


def test_r1_exemplo_docstring_uma_troca():
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1


def test_r1_exemplo_docstring_ja_palindromo():
    assert smallest_change([1, 2, 3, 2, 1]) == 0


# R1 — Casos de contorno: tamanho do array (len // 2 == 0, 1, ímpar, par)


def test_r1_array_vazio_retorna_zero():
    assert smallest_change([]) == 0


def test_r1_um_elemento_retorna_zero():
    assert smallest_change([7]) == 0


def test_r1_dois_elementos_iguais_retorna_zero():
    assert smallest_change([5, 5]) == 0


def test_r1_dois_elementos_diferentes_retorna_um():
    assert smallest_change([5, 6]) == 1


def test_r1_tres_elementos_palindromo_retorna_zero():
    assert smallest_change([1, 9, 1]) == 0


def test_r1_tres_elementos_nao_palindromo_retorna_um():
    assert smallest_change([1, 9, 2]) == 1


def test_r1_quatro_elementos_todos_diferentes_retorna_dois():
    assert smallest_change([1, 2, 3, 4]) == 2


def test_r1_quatro_elementos_palindromo_retorna_zero():
    assert smallest_change([1, 2, 2, 1]) == 0


def test_r1_cinco_elementos_apenas_meio_diferente_retorna_zero():
    # Elemento central não entra na comparação
    assert smallest_change([1, 2, 99, 2, 1]) == 0


def test_r1_cinco_elementos_um_par_diferente_retorna_um():
    assert smallest_change([1, 2, 3, 4, 5]) == 2


# R1 — Ramo "if arr[i] != arr[n-i-1]" (verdadeiro e falso)


def test_r1_par_externo_diferente_conta_uma_vez():
    # Apenas o primeiro par difere
    assert smallest_change([1, 2, 3, 2, 9]) == 1


def test_r1_par_interno_diferente_conta_uma_vez():
    assert smallest_change([1, 2, 3, 9, 1]) == 1


def test_r1_todos_pares_iguais_nao_conta_nada():
    assert smallest_change([4, 4, 4, 4, 4, 4]) == 0


def test_r1_todos_pares_diferentes_conta_metade():
    assert smallest_change([1, 2, 3, 4, 5, 6]) == 3


# R1 — Laço for: apenas metade do array é percorrida (não conta duas vezes o mesmo par)


def test_r1_par_diferente_nao_eh_contado_duas_vezes():
    # [1,2] vs [2,1]: é um único par divergente, resultado 1 (não 2)
    assert smallest_change([1, 2, 2, 1, 3]) == 0
    assert smallest_change([1, 2, 1, 3]) == 1


def test_r1_contagem_considera_somente_metade_inteira_em_par():
    assert smallest_change([1, 2, 3, 4, 5, 6, 7, 8]) == 4


# R1 — Tipos de elementos (comparação por igualdade)


def test_r1_elementos_negativos():
    assert smallest_change([-1, 0, -2]) == 1
    assert smallest_change([-1, 0, -1]) == 0


def test_r1_elementos_repetidos_com_valores_grandes():
    assert smallest_change([10**9, 1, 10**9]) == 0
    assert smallest_change([10**9, 1, -(10**9)]) == 1


def test_r1_elementos_zero_iguais_e_diferentes():
    assert smallest_change([0, 0, 0, 0]) == 0
    assert smallest_change([0, 1, 0, 2]) == 1


def test_r1_nao_modifica_array_original():
    arr = [1, 2, 3, 5, 4, 7, 9, 6]
    copia = list(arr)
    smallest_change(arr)
    assert arr == copia


# R1 — Entradas inválidas: o código não valida tipo; cobrimos o comportamento atual


def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        smallest_change(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        smallest_change(5)


def test_r1_string_compara_caracteres():
    # Strings são sequências; o código compara caracteres
    assert smallest_change("abba") == 0
    assert smallest_change("abca") == 1


def test_r1_tupla_funciona_como_sequencia():
    assert smallest_change((1, 2, 1)) == 0
    assert smallest_change((1, 2, 3)) == 1
