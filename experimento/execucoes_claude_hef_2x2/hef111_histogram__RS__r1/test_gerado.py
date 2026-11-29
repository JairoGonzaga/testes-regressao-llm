import pytest
from alvo import histogram


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_todas_letras_distintas():
    assert histogram('a b c') == {'a': 1, 'b': 1, 'c': 1}


def test_r1_exemplo_dois_empates():
    assert histogram('a b b a') == {'a': 2, 'b': 2}


def test_r1_exemplo_empate_com_maior_frequencia_repetida():
    assert histogram('a b c a b') == {'a': 2, 'b': 2}


def test_r1_exemplo_unico_vencedor():
    assert histogram('b b b b a') == {'b': 4}


def test_r1_exemplo_string_vazia():
    assert histogram('') == {}


# ---------------------------------------------------------------------------
# R1 - Caminho: t permanece 0 (nenhum token válido) -> retorno vazio
# ---------------------------------------------------------------------------

def test_r1_somente_espacos_retorna_vazio():
    # split(" ") gera apenas tokens vazios -> condição "i != ''" nunca é verdadeira
    assert histogram(' ') == {}


def test_r1_multiplos_espacos_somente_retorna_vazio():
    assert histogram('     ') == {}


# ---------------------------------------------------------------------------
# R1 - Caminho: um único token
# ---------------------------------------------------------------------------

def test_r1_uma_unica_letra():
    assert histogram('a') == {'a': 1}


def test_r1_uma_unica_letra_repetida():
    assert histogram('z z z') == {'z': 3}


# ---------------------------------------------------------------------------
# R1 - Valores-limite da comparação list1.count(i) > t
# ---------------------------------------------------------------------------

def test_r1_limite_contagem_igual_ao_maximo_atual_nao_substitui_mas_entra_no_filtro():
    # 'a' aparece 2x, 'b' aparece 2x: ambos devem ser incluídos (count == t)
    assert histogram('a a b b') == {'a': 2, 'b': 2}


def test_r1_limite_contagem_um_acima_substitui_maximo():
    # 'b' (3x) supera 'a' (2x): somente 'b' permanece
    assert histogram('a a b b b') == {'b': 3}


def test_r1_limite_primeiro_elemento_tem_maior_contagem():
    assert histogram('x x x y y') == {'x': 3}


def test_r1_limite_ultimo_elemento_tem_maior_contagem():
    assert histogram('y y x x x') == {'x': 3}


def test_r1_limite_contagem_diferenca_de_um():
    assert histogram('a a a b b') == {'a': 3}


def test_r1_limite_todos_com_contagem_um_retornam_todos():
    assert histogram('p q r s') == {'p': 1, 'q': 1, 'r': 1, 's': 1}


# ---------------------------------------------------------------------------
# R1 - Caminho: "if t > 0" falso vs verdadeiro
# ---------------------------------------------------------------------------

def test_r1_t_zero_sem_tokens_validos_nao_popula_dict():
    assert histogram('  ') == {}


def test_r1_t_positivo_popula_dict():
    assert histogram('k') == {'k': 1}


# ---------------------------------------------------------------------------
# R1 - Caminho: laço interno filtra por count == t
# ---------------------------------------------------------------------------

def test_r1_filtra_somente_letras_com_contagem_maxima():
    assert histogram('a b c a b d') == {'a': 2, 'b': 2}


def test_r1_letra_de_menor_contagem_nao_aparece():
    assert histogram('m n n o o o') == {'o': 3}


def test_r1_tres_empates_todos_retornados():
    assert histogram('a b c a b c') == {'a': 2, 'b': 2, 'c': 2}


# ---------------------------------------------------------------------------
# R1 - Comportamento com espaços extras / separação por espaço simples
# ---------------------------------------------------------------------------

def test_r1_espaco_duplo_gera_token_vazio_ignorado():
    # 'a  b' -> ['a', '', 'b']; token vazio é ignorado
    assert histogram('a  b') == {'a': 1, 'b': 1}


def test_r1_espaco_no_inicio_ignorado():
    assert histogram(' a b') == {'a': 1, 'b': 1}


def test_r1_espaco_no_fim_ignorado():
    assert histogram('a b ') == {'a': 1, 'b': 1}


def test_r1_espaco_no_inicio_e_fim_com_repeticao():
    assert histogram(' a a ') == {'a': 2}


# ---------------------------------------------------------------------------
# R1 - Tokens não-letra são tratados como qualquer outro token
# ---------------------------------------------------------------------------

def test_r1_token_numerico_e_contado_como_qualquer_token():
    assert histogram('1 1 2') == {'1': 2}


def test_r1_token_multicaracter_e_contado_como_palavra_inteira():
    assert histogram('ab ab cd') == {'ab': 2}


def test_r1_maiusculas_sao_distintas_de_minusculas():
    assert histogram('a A a') == {'a': 2}


def test_r1_maiusculas_e_minusculas_empatadas():
    assert histogram('a A') == {'a': 1, 'A': 1}


# ---------------------------------------------------------------------------
# R1 - Entradas inválidas (comportamento atual: tipos não-str)
# ---------------------------------------------------------------------------

def test_r1_entrada_none_levanta_attribute_error():
    with pytest.raises(AttributeError):
        histogram(None)


def test_r1_entrada_inteira_levanta_attribute_error():
    with pytest.raises(AttributeError):
        histogram(123)


def test_r1_entrada_lista_levanta_attribute_error():
    # listas não possuem o método split(" ")
    with pytest.raises(AttributeError):
        histogram(['a', 'b'])


def test_r1_entrada_bytes_levanta_type_error():
    # bytes.split exige argumento do tipo bytes, não str
    with pytest.raises(TypeError):
        histogram(b'a b')


# ---------------------------------------------------------------------------
# R1 - Retorno é sempre um dict (tipo)
# ---------------------------------------------------------------------------

def test_r1_retorno_e_dict_com_entrada_valida():
    assert isinstance(histogram('a b'), dict)


def test_r1_retorno_e_dict_com_entrada_vazia():
    assert isinstance(histogram(''), dict)


def test_r1_retorno_e_novo_objeto_a_cada_chamada():
    r1 = histogram('a b')
    r2 = histogram('a b')
    assert r1 == r2
    assert r1 is not r2
