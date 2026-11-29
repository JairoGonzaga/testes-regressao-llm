import pytest
from alvo import add


# R1 - Soma os elementos pares que estão em índices ímpares.

def test_r1_exemplo_da_docstring():
    # Exemplo documentado: índice 1 tem 2 (par) e índice 3 tem 7 (ímpar).
    assert add([4, 2, 6, 7]) == 2


def test_r1_lista_com_um_elemento_retorna_zero():
    # range(1, 1, 2) é vazio, então a soma é 0.
    assert add([5]) == 0


def test_r1_lista_com_um_elemento_par_retorna_zero():
    # Mesmo com elemento par, o índice 0 não é ímpar.
    assert add([2]) == 0


def test_r1_lista_com_dois_elementos_par_no_indice_1():
    assert add([1, 2]) == 2


def test_r1_lista_com_dois_elementos_impar_no_indice_1():
    assert add([2, 1]) == 0


def test_r1_ignora_pares_em_indices_pares():
    # Índices pares (0, 2, 4) com valores pares não entram na soma.
    assert add([2, 1, 4, 3, 6]) == 0


def test_r1_soma_apenas_pares_em_indices_impares():
    # Índices ímpares: 1 (3, ímpar), 3 (4, par), 5 (6, par).
    assert add([0, 3, 0, 4, 0, 6]) == 10


def test_r1_todos_indices_impares_pares():
    assert add([1, 2, 3, 4, 5, 6, 7, 8]) == 2 + 4 + 6 + 8


def test_r1_todos_indices_impares_impares():
    assert add([0, 1, 0, 3, 0, 5]) == 0


def test_r1_valores_zero_em_indice_impar_sao_pares():
    # 0 % 2 == 0, então entra na soma.
    assert add([7, 0]) == 0
    assert add([7, 0, 7, 0]) == 0
    assert add([7, 5, 7, 0]) == 0


def test_r1_zero_em_indice_impar_com_outros_pares():
    assert add([1, 0, 1, 4]) == 4


def test_r1_negativos_pares_em_indice_impar():
    # -2 % 2 == 0 em Python, então entra na soma.
    assert add([0, -2]) == -2


def test_r1_negativos_impares_em_indice_impar_sao_ignorados():
    # -3 % 2 == 1 em Python, então é ignorado.
    assert add([0, -3]) == 0


def test_r1_mistura_positivos_e_negativos_pares():
    # Índices ímpares: 1 (-4, par), 3 (6, par), 5 (-7, ímpar).
    assert add([0, -4, 0, 6, 0, -7]) == 2


def test_r1_lista_com_indice_impar_no_limite_final():
    # Último índice ímpar em lista de tamanho par.
    assert add([0, 2, 0, 4]) == 6


def test_r1_lista_de_tamanho_impar_ultimo_indice_par_ignorado():
    # Tamanho 5: índices ímpares são 1 e 3; o índice 4 (par) não entra.
    assert add([0, 2, 0, 4, 100]) == 6


def test_r1_valores_grandes():
    assert add([0, 10**9, 0, 10**9 + 1]) == 10**9


def test_r1_nao_modifica_a_lista_original():
    lst = [4, 2, 6, 7]
    add(lst)
    assert lst == [4, 2, 6, 7]


def test_r1_resultado_independe_de_elementos_em_indices_pares():
    assert add([999, 2, -999, 4]) == add([0, 2, 0, 4]) == 6


def test_r1_lista_vazia_levanta_indexerror_ou_retorna_zero():
    # A docstring exige lista não vazia; o código atual retorna 0 para lista vazia.
    assert add([]) == 0


@pytest.mark.parametrize(
    "entrada, esperado",
    [
        ([4, 2, 6, 7], 2),
        ([5], 0),
        ([1, 2], 2),
        ([2, 1], 0),
        ([0, 2, 0, 4, 100], 6),
    ],
)
def test_r1_parametrizado_casos_representativos(entrada, esperado):
    assert add(entrada) == esperado
