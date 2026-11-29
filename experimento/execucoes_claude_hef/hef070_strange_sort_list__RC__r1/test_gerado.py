import pytest
from alvo import strange_sort_list


# ---------------------------------------------------------------------------
# R1 — Ordem "estranha": começa pelo mínimo, depois máximo dos restantes,
#      alternando até esvaziar a lista.
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_1_2_3_4():
    assert strange_sort_list([1, 2, 3, 4]) == [1, 4, 2, 3]


def test_r1_exemplo_docstring_todos_iguais():
    assert strange_sort_list([5, 5, 5, 5]) == [5, 5, 5, 5]


def test_r1_exemplo_docstring_lista_vazia():
    assert strange_sort_list([]) == []


def test_r1_nao_modifica_ordem_de_entrada_em_sentido_estrito():
    # Fixa o comportamento atual: a função consome a lista recebida
    # (usa remove), portanto a entrada é esvaziada.
    entrada = [3, 1, 2]
    strange_sort_list(entrada)
    assert entrada == []


# ---------------------------------------------------------------------------
# R1 — Caminho do laço `while lst` e do `if switch` (inicia com min).
# ---------------------------------------------------------------------------

def test_r1_caminho_switch_inicia_com_minimo():
    # Primeiro elemento deve ser o mínimo.
    assert strange_sort_list([9, 3, 7])[0] == 3


def test_r1_caminho_switch_segundo_elemento_maximo_dos_restantes():
    assert strange_sort_list([9, 3, 7])[1] == 9


def test_r1_caminho_switch_terceiro_elemento_minimo_dos_restantes():
    assert strange_sort_list([9, 3, 7])[2] == 7


def test_r1_caminho_switch_alterna_min_max_completo():
    assert strange_sort_list([9, 3, 7]) == [3, 9, 7]


# ---------------------------------------------------------------------------
# R1 — Valores-limite do laço: 0, 1 e 2 elementos.
# ---------------------------------------------------------------------------

def test_r1_limite_lista_vazia_retorna_lista_vazia():
    assert strange_sort_list([]) == []


def test_r1_limite_um_elemento():
    assert strange_sort_list([42]) == [42]


def test_r1_limite_dois_elementos_ordem_crescente():
    assert strange_sort_list([1, 2]) == [1, 2]


def test_r1_limite_dois_elementos_ordem_decrescente():
    # Min é tomado primeiro, depois o único restante (que é o máximo).
    assert strange_sort_list([2, 1]) == [1, 2]


def test_r1_limite_tres_elementos():
    assert strange_sort_list([1, 2, 3]) == [1, 3, 2]


# ---------------------------------------------------------------------------
# R1 — Caminho do `if switch` falso (max) e `else` do switch.
# ---------------------------------------------------------------------------

def test_r1_caminho_else_switch_escolhe_maximo_no_segundo_passo():
    assert strange_sort_list([10, 20, 30, 40])[1] == 40


def test_r1_caminho_else_switch_escolhe_maximo_no_quarto_passo_ausente():
    # Com 4 elementos o passo 4 é min (switch volta a True).
    resultado = strange_sort_list([10, 20, 30, 40])
    assert resultado[3] == 30


# ---------------------------------------------------------------------------
# R1 — Duplicatas: `lst.remove` remove apenas a primeira ocorrência.
# ---------------------------------------------------------------------------

def test_r1_duplicatas_mistura_com_repeticao():
    assert strange_sort_list([1, 1, 2, 2]) == [1, 2, 1, 2]


def test_r1_duplicatas_todos_iguais_mantem_tamanho():
    assert len(strange_sort_list([7, 7, 7])) == 3


def test_r1_duplicatas_preserva_multiplicidade():
    resultado = strange_sort_list([4, 1, 4, 1, 4])
    assert sorted(resultado) == [1, 1, 4, 4, 4]


# ---------------------------------------------------------------------------
# R1 — Valores negativos e zero (fronteira numérica).
# ---------------------------------------------------------------------------

def test_r1_valores_negativos():
    assert strange_sort_list([-5, -1, -3]) == [-5, -1, -3]


def test_r1_valores_misto_negativo_zero_positivo():
    assert strange_sort_list([0, -2, 5, -7]) == [-7, 5, -2, 0]


def test_r1_zero_isolado():
    assert strange_sort_list([0]) == [0]


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas: o código atual não valida tipo.
#      Fixa o comportamento atual (TypeError vindo de min/max/remove).
# ---------------------------------------------------------------------------



def test_r1_entrada_invalida_inteiro_levanta_typeerror():
    with pytest.raises(TypeError):
        strange_sort_list(5)


def test_r1_entrada_mista_tipos_levanta_typeerror():
    with pytest.raises(TypeError):
        strange_sort_list([1, "a", 2])


# ---------------------------------------------------------------------------
# R1 — Tipos não-inteiros aceitos pelo código (floats, strings homogêneas).
# ---------------------------------------------------------------------------

def test_r1_floats_funcionam():
    assert strange_sort_list([1.5, 0.5, 2.5]) == [0.5, 2.5, 1.5]


def test_r1_strings_homogeneas_funcionam():
    assert strange_sort_list(["b", "a", "c"]) == ["a", "c", "b"]
