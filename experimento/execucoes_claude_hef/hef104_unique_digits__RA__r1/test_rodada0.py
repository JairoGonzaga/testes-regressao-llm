import pytest
from alvo import unique_digits


# R1 — Retorna lista ordenada crescente dos elementos sem nenhum dígito par.


# --- Exemplos da docstring ---

def test_r1_exemplo_docstring_1():
    assert unique_digits([15, 33, 1422, 1]) == [1, 15, 33]


def test_r1_exemplo_docstring_2():
    assert unique_digits([152, 323, 1422, 10]) == []


# --- Caminho: lista vazia (laço não executa) ---

def test_r1_lista_vazia_retorna_lista_vazia():
    assert unique_digits([]) == []


# --- Caminho: todos os elementos válidos ---

def test_r1_todos_elementos_validos():
    assert unique_digits([1, 3, 5, 7, 9]) == [1, 3, 5, 7, 9]


# --- Caminho: nenhum elemento válido ---

def test_r1_nenhum_elemento_valido():
    assert unique_digits([2, 4, 6, 8, 0]) == []


# --- Caminho: mistura de válidos e inválidos ---

def test_r1_mistura_valido_invalido():
    assert unique_digits([2, 3, 4, 5]) == [3, 5]


# --- Valores-limite do dígito (comparação % 2 == 1) ---

def test_r1_limite_digito_zero_invalida():
    # 0 é par: número com 0 deve ser excluído
    assert unique_digits([10]) == []


def test_r1_limite_digito_um_valida():
    # 1 é o menor dígito ímpar
    assert unique_digits([1]) == [1]


def test_r1_limite_digito_nove_valida():
    # 9 é o maior dígito ímpar
    assert unique_digits([9]) == [9]


def test_r1_limite_digito_oito_invalida():
    # 8 é o maior dígito par
    assert unique_digits([8]) == []


def test_r1_limite_digito_dois_invalida():
    # 2 é o menor dígito par positivo
    assert unique_digits([2]) == []


def test_r1_um_digito_par_no_meio_invalida_numero():
    # Basta um dígito par para excluir o número
    assert unique_digits([1351]) == [1351]
    assert unique_digits([1352]) == []
    assert unique_digits([2135]) == []


def test_r1_todos_digitos_pares_exceto_ultimo():
    assert unique_digits([2468, 9]) == [9]


# --- Números com múltiplos dígitos ---

def test_r1_numero_todo_impar_multiplos_digitos():
    assert unique_digits([13579]) == [13579]


def test_r1_numero_com_zero_no_final_invalida():
    assert unique_digits([130]) == []


# --- Ordenação crescente (sorted) ---

def test_r1_ordenacao_crescente_basica():
    assert unique_digits([33, 15, 1]) == [1, 15, 33]


def test_r1_ordenacao_ocorre_apos_filtro():
    assert unique_digits([9, 7, 3, 1]) == [1, 3, 7, 9]


def test_r1_ordenacao_numerica_nao_lexicografica():
    # Ordenação deve ser numérica: 9 < 10 < 100, mas 10 e 100 são pares
    # Usa ímpares com diferentes comprimentos
    assert unique_digits([99, 9, 111]) == [9, 99, 111]


def test_r1_ordenacao_lexicografica_difere_da_numerica():
    # Lexicograficamente "111" < "19" < "3", numericamente 3 < 19 < 111
    assert unique_digits([3, 111, 19]) == [3, 19, 111]


# --- Elementos repetidos (sem deduplicação no código atual) ---

def test_r1_elementos_repetidos_sao_mantidos():
    assert unique_digits([1, 1, 3, 3]) == [1, 1, 3, 3]


def test_r1_repeticao_de_elemento_invalido_nao_aparece():
    assert unique_digits([2, 2, 1]) == [1]


# --- Elemento único ---

def test_r1_unico_elemento_valido():
    assert unique_digits([7]) == [7]


def test_r1_unico_elemento_invalido():
    assert unique_digits([4]) == []


# --- Entradas inválidas / bordas de tipo ---

def test_r1_zero_isolado_invalido():
    # 0 contém dígito par
    assert unique_digits([0]) == []


def test_r1_elemento_zero_com_validos():
    assert unique_digits([0, 1, 3]) == [1, 3]


def test_r1_lista_grande_de_validos_mantem_ordem():
    entrada = list(range(1, 200, 2))  # todos ímpares de 1 a 199
    # Números de 1 a 199 com todos os dígitos ímpares
    esperado = sorted(n for n in entrada if all(int(c) % 2 == 1 for c in str(n)))
    assert unique_digits(entrada) == esperado


@pytest.mark.parametrize("entrada, esperado", [
    ([], []),
    ([1], [1]),
    ([2], []),
    ([11, 22, 33], [11, 33]),
    ([101], []),
    ([111], [111]),
])
def test_r1_parametrizado_casos_diversos(entrada, esperado):
    assert unique_digits(entrada) == esperado
