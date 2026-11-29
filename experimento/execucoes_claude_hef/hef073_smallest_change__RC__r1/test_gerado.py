import pytest
from alvo import smallest_change


# R1 — Número mínimo de trocas para tornar o array palindrômico
# Exemplos da docstring

def test_r1_exemplo_docstring_oito_elementos():
    assert smallest_change([1, 2, 3, 5, 4, 7, 9, 6]) == 4


def test_r1_exemplo_docstring_sete_elementos():
    assert smallest_change([1, 2, 3, 4, 3, 2, 2]) == 1


def test_r1_exemplo_docstring_ja_palindromo():
    assert smallest_change([1, 2, 3, 2, 1]) == 0


# R1 — Casos de contorno: arrays vazios e de tamanho 1

def test_r1_array_vazio_retorna_zero():
    assert smallest_change([]) == 0


def test_r1_um_elemento_retorna_zero():
    assert smallest_change([7]) == 0


# R1 — Tamanho 2: laço executa uma vez (len // 2 == 1)

def test_r1_dois_elementos_iguais_retorna_zero():
    assert smallest_change([4, 4]) == 0


def test_r1_dois_elementos_diferentes_retorna_um():
    assert smallest_change([4, 5]) == 1


# R1 — Tamanho 3: índice central não é comparado

def test_r1_tres_elementos_palindromo_retorna_zero():
    assert smallest_change([1, 9, 1]) == 0


def test_r1_tres_elementos_extremos_diferentes_retorna_um():
    assert smallest_change([1, 9, 2]) == 1


def test_r1_tres_elementos_central_diferente_nao_conta():
    # O elemento central nunca é comparado com ele mesmo
    assert smallest_change([3, 1, 3]) == 0


# R1 — Ramo "arr[i] != arr[n-i-1]" verdadeiro e falso

def test_r1_todos_iguais_retorna_zero():
    assert smallest_change([5, 5, 5, 5, 5, 5]) == 0


def test_r1_todos_pares_diferentes_retorna_metade():
    # Array de 6 elementos: 3 pares, todos divergentes
    assert smallest_change([1, 2, 3, 4, 5, 6]) == 3


def test_r1_um_par_divergente_em_array_par():
    assert smallest_change([1, 2, 3, 3, 1, 1]) == 1




def test_r1_apenas_primeiro_par_divergente():
    assert smallest_change([1, 2, 2, 2, 2, 2]) == 1


def test_r1_apenas_ultimo_par_divergente():
    assert smallest_change([2, 2, 2, 2, 2, 1]) == 1


# R1 — Contagem acumulada: número de divergências cresce linearmente

@pytest.mark.parametrize(
    "arr, esperado",
    [
        ([1, 2, 3, 4], 2),
        ([1, 2, 3, 4, 5, 6, 7, 8], 4),
        ([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5),
        ([1, 0, 0, 0, 0, 0, 0, 0, 0, 2], 1),
    ],
)
def test_r1_contagem_de_divergencias_parametrizada(arr, esperado):
    assert smallest_change(arr) == esperado


# R1 — Valores negativos, zero e grandes inteiros são tratados como inteiros comuns

def test_r1_valores_negativos():
    assert smallest_change([-1, 0, -2]) == 1
    assert smallest_change([-3, 5, -3]) == 0


def test_r1_zero_e_inteiros_grandes():
    assert smallest_change([0, 10**12, 0]) == 0
    assert smallest_change([0, 10**12, 1]) == 1


# R1 — Palíndromo com elementos repetidos mas posições divergentes

def test_r1_palindromo_de_mesmo_valor_com_centro_diferente():
    assert smallest_change([8, 8, 1, 8, 8]) == 0




# R1 — Entrada não é modificada (função apenas lê o array)

def test_r1_nao_modifica_a_entrada():
    arr = [1, 2, 3, 5, 4, 7, 9, 6]
    copia = list(arr)
    smallest_change(arr)
    assert arr == copia


# R1 — Entradas inválidas: o código atual não valida tipos

def test_r1_none_levanta_type_error():
    with pytest.raises(TypeError):
        smallest_change(None)


def test_r1_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        smallest_change(5)


def test_r1_string_compara_caracteres():
    # Strings são sequências: o código funciona sobre caracteres
    assert smallest_change("abcba") == 0
    assert smallest_change("abca") == 1


def test_r1_lista_com_tipos_mistos_comparada_por_igualdade():
    # Comparação por igualdade do Python: 1 == 1.0 é verdadeiro
    assert smallest_change([1, "a", 1.0]) == 0
    assert smallest_change([1, "a", 2]) == 1
