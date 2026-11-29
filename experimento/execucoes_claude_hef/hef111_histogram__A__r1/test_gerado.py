import pytest
from alvo import histogram


# R1 — Retorna dicionário com a(s) letra(s) de maior repetição e sua contagem.
# Se várias letras empatarem na maior ocorrência, todas são retornadas.

def test_r1_letras_distintas_todas_com_contagem_um():
    # Exemplo da docstring: todas as letras aparecem uma vez, todas são retornadas.
    assert histogram('a b c') == {'a': 1, 'b': 1, 'c': 1}


def test_r1_empate_retorna_todas_as_letras_mais_frequentes():
    # Exemplo da docstring: 'a' e 'b' empatam com 2 ocorrências cada.
    assert histogram('a b b a') == {'a': 2, 'b': 2}


def test_r1_empate_com_letra_menos_frequente_excluida():
    # Exemplo da docstring: 'c' aparece uma vez e não entra no resultado.
    assert histogram('a b c a b') == {'a': 2, 'b': 2}


def test_r1_unica_letra_mais_frequente():
    # Exemplo da docstring: apenas 'b' tem a maior contagem.
    assert histogram('b b b b a') == {'b': 4}


def test_r1_entrada_vazia_retorna_dicionario_vazio():
    # Exemplo da docstring: string vazia resulta em dicionário vazio.
    assert histogram('') == {}


def test_r1_resultado_e_dicionario():
    # Verifica o tipo de retorno descrito pela regra (dicionário).
    assert isinstance(histogram('a b c'), dict)


def test_r1_valor_limite_uma_unica_letra():
    # Fronteira: uma única letra na entrada é a de maior repetição com contagem 1.
    assert histogram('a') == {'a': 1}


def test_r1_valor_limite_uma_letra_repetida():
    # Fronteira: uma letra repetida muitas vezes é retornada com sua contagem.
    assert histogram('a a a a a') == {'a': 5}


def test_r1_empate_entre_tres_letras():
    # Empate com mais de duas letras: todas devem ser retornadas.
    assert histogram('x y z x y z') == {'x': 2, 'y': 2, 'z': 2}


def test_r1_contagem_correta_com_empate_parcial():
    # Letras com contagens 3, 3 e 1: somente as duas de maior contagem são retornadas.
    assert histogram('a a a b b b c') == {'a': 3, 'b': 3}
