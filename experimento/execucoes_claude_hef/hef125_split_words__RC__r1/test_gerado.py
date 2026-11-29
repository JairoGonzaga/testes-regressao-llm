import pytest
from alvo import split_words


# ---------------------------------------------------------------------------
# R1 — Caminho 1: texto contém espaço -> split() por whitespace
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_espaco():
    assert split_words("Hello world!") == ["Hello", "world!"]


def test_r1_espaco_com_virgula_prioriza_espaco():
    # Tem espaço e vírgula: o espaço tem precedência, vírgula não separa.
    assert split_words("Hello,world! foo") == ["Hello,world!", "foo"]


def test_r1_multiplos_espacos_consecutivos():
    # split() sem argumento colapsa sequências de whitespace.
    assert split_words("a   b    c") == ["a", "b", "c"]


def test_r1_espaco_no_inicio_e_fim_ignorado():
    assert split_words("  Hello world  ") == ["Hello", "world"]


def test_r1_apenas_espacos_retorna_lista_vazia():
    assert split_words("     ") == []






def test_r1_um_unico_espaco_limite_inferior():
    assert split_words("a b") == ["a", "b"]


# ---------------------------------------------------------------------------
# R1 — Caminho 2: sem espaço, com vírgula -> troca ',' por ' ' e split
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_virgula():
    assert split_words("Hello,world!") == ["Hello", "world!"]


def test_r1_virgulas_multiplas():
    assert split_words("a,b,c,d") == ["a", "b", "c", "d"]


def test_r1_virgulas_consecutivas_colapsam():
    # ',,' vira '  ' e split() descarta os vazios.
    assert split_words("a,,b") == ["a", "b"]


def test_r1_virgula_no_inicio_e_fim():
    assert split_words(",a,b,") == ["a", "b"]


def test_r1_apenas_virgulas_retorna_lista_vazia():
    assert split_words(",,,") == []


def test_r1_um_unico_virgula_limite_inferior():
    assert split_words("a,b") == ["a", "b"]


# ---------------------------------------------------------------------------
# R1 — Caminho 3: sem espaço e sem vírgula -> contagem de letras minúsculas
#      de ordem ímpar (ord(c) % 2 == 0 com ord('a') = 97 -> índice par)
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_contagem():
    assert split_words("abcdef") == 3


def test_r1_string_vazia_retorna_zero():
    # Limite: nenhuma vírgula nem espaço, nenhum caractere -> 0.
    assert split_words("") == 0


def test_r1_uma_letra_par_ord_conta():
    # 'a' (97) é ímpar em ord, mas ord % 2 == 1 -> não conta; 'b' (98) conta.
    assert split_words("b") == 1


def test_r1_uma_letra_impar_ord_nao_conta():
    assert split_words("a") == 0


def test_r1_todas_as_minusculas():
    # Conta as que têm ord par: b, d, f, h, j, l, n, p, r, t, v, x, z -> 13
    alfabeto = "abcdefghijklmnopqrstuvwxyz"
    assert split_words(alfabeto) == 13


def test_r1_apenas_maiusculas_retorna_zero():
    assert split_words("ABCDEF") == 0


def test_r1_digitos_e_simbolos_nao_contam():
    assert split_words("123!@#") == 0


def test_r1_mistura_maiusculas_minusculas_conta_so_minusculas():
    # 'b' (98) e 'd' (100) são minúsculas com ord par; 'B' e 'D' não contam.
    assert split_words("BbDd") == 2


def test_r1_limite_a_e_z():
    # 'a' (97) ímpar -> não; 'z' (122) par -> conta.
    assert split_words("az") == 1


def test_r1_caracteres_acentuados_minusculos():
    # 'é' é minúscula (islower True); ord('é') = 233 ímpar -> não conta.
    # 'ç' ord = 231 ímpar -> não conta. 'ã' ord = 227 ímpar -> não conta.
    assert split_words("é") == 0
    # 'ê' ord = 234 par -> conta.
    assert split_words("ê") == 1


def test_r1_contagem_repetida_conta_cada_ocorrencia():
    assert split_words("bbbb") == 4


def test_r1_contagem_nao_separa_por_espaco_mas_espaco_nunca_chega_aqui():
    # Sanidade: com espaço presente, nunca retorna int.
    resultado = split_words("ab cd")
    assert isinstance(resultado, list)


# ---------------------------------------------------------------------------
# R1 — Tipos de retorno por caminho
# ---------------------------------------------------------------------------

def test_r1_retorno_lista_quando_ha_espaco():
    assert isinstance(split_words("x y"), list)


def test_r1_retorno_lista_quando_ha_virgula():
    assert isinstance(split_words("x,y"), list)


def test_r1_retorno_int_quando_sem_separadores():
    assert isinstance(split_words("xy"), int)


# ---------------------------------------------------------------------------
# Entradas inválidas (comportamento atual: TypeError ao receber não-string)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_type_error():
    with pytest.raises(TypeError):
        split_words(None)


def test_r1_entrada_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        split_words(123)


def test_r1_entrada_lista_levanta_type_error():
    # 'in' funciona com lista, mas .split()/.replace() não existem em lista
    # quando " " não está na lista; o comportamento atual depende do caminho.
    # Aqui a lista ["a"] não contém " " nem ","; cai na contagem e itera
    # elementos: 'a'.islower() True, ord('a')=97 ímpar -> 0.
    assert split_words(["a"]) == 0
