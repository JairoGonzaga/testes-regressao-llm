import pytest
from alvo import histogram


# ---------------------------------------------------------------------------
# R1 — Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_tres_letras_distintas():
    assert histogram('a b c') == {'a': 1, 'b': 1, 'c': 1}


def test_r1_exemplo_a_b_b_a_empate():
    assert histogram('a b b a') == {'a': 2, 'b': 2}


def test_r1_exemplo_a_b_c_a_b_empate_parcial():
    assert histogram('a b c a b') == {'a': 2, 'b': 2}


def test_r1_exemplo_maioria_absoluta():
    assert histogram('b b b b a') == {'b': 4}


def test_r1_exemplo_string_vazia():
    assert histogram('') == {}


# ---------------------------------------------------------------------------
# R1 — Caminho: string vazia / sem letras válidas (t == 0, if t>0 falso)
# ---------------------------------------------------------------------------

def test_r1_somente_espacos_retorna_vazio():
    # split(" ") gera apenas ''; t permanece 0 -> dict vazio
    assert histogram(' ') == {}


def test_r1_multiplos_espacos_retorna_vazio():
    assert histogram('   ') == {}


# ---------------------------------------------------------------------------
# R1 — Caminho: elemento único
# ---------------------------------------------------------------------------

def test_r1_uma_unica_letra():
    assert histogram('a') == {'a': 1}


def test_r1_uma_letra_repetida_sem_espacos_extras():
    assert histogram('x x') == {'x': 2}


# ---------------------------------------------------------------------------
# R1 — Limites da condição (list1.count(i) > t): empate no primeiro valor
# e troca de máximo ao longo da iteração
# ---------------------------------------------------------------------------

def test_r1_maximo_aparece_depois_de_valor_menor():
    # 'a' tem contagem 1 (menor), 'b' tem 3 (maior) -> só 'b'
    assert histogram('a b b b') == {'b': 3}


def test_r1_maximo_aparece_antes_de_valor_menor():
    assert histogram('b b b a') == {'b': 3}


def test_r1_contagem_igual_ao_limite_entra_no_resultado():
    # 'a' e 'b' ambos com contagem 2 == t -> ambos retornam
    assert histogram('a a b b c') == {'a': 2, 'b': 2}


def test_r1_contagem_um_abaixo_do_maximo_nao_entra():
    # 'c' tem 1, máximo é 2 ('a') -> 'c' excluído
    assert histogram('a a c') == {'a': 2}


def test_r1_empate_entre_tres_letras():
    assert histogram('a a b b c c') == {'a': 2, 'b': 2, 'c': 2}


def test_r1_empate_com_ordem_inversa():
    assert histogram('c c b b a a') == {'c': 2, 'b': 2, 'a': 2}


# ---------------------------------------------------------------------------
# R1 — Condição `i != ''`: espaços duplicados produzem tokens vazios que
# não devem ser contados nem contribuir ao máximo
# ---------------------------------------------------------------------------





def test_r1_espacos_iniciais_nao_afetam_resultado():
    assert histogram(' a a b') == {'a': 2}


def test_r1_espacos_finais_nao_afetam_resultado():
    assert histogram('a a b ') == {'a': 2}


def test_r1_so_vazios_com_muitas_ocorrencias_retorna_vazio():
    # Muitos '' não podem virar máximo
    assert histogram('      ') == {}


# ---------------------------------------------------------------------------
# R1 — Entradas com letras repetidas em posições variadas (laço externo e
# verificação de igualdade ==t)
# ---------------------------------------------------------------------------

def test_r1_todas_letras_iguais_muitas_vezes():
    assert histogram('z z z z z z z') == {'z': 7}


def test_r1_alfabeto_completo_uma_vez_cada():
    entrada = ' '.join('abcdefghijklmnopqrstuvwxyz')
    esperado = {c: 1 for c in 'abcdefghijklmnopqrstuvwxyz'}
    assert histogram(entrada) == esperado


def test_r1_mistura_empate_e_maximo_maior():
    # 'a' 2, 'b' 2, 'c' 3 -> só 'c'
    assert histogram('a a b b c c c') == {'c': 3}


def test_r1_resultado_ignora_letras_de_menor_contagem_no_inicio_e_fim():
    assert histogram('d a a b b b c') == {'b': 3}


# ---------------------------------------------------------------------------
# R1 — Comportamento com caracteres não-minúsculos / não letras (o código
# não valida; fixa o comportamento atual: trata como token comum)
# ---------------------------------------------------------------------------

def test_r1_maiusculas_sao_tratadas_como_tokens_distintos():
    assert histogram('A a A') == {'A': 2}


def test_r1_digitos_sao_tratados_como_tokens():
    assert histogram('1 1 2') == {'1': 2}


def test_r1_tabulacao_nao_separa_tokens():
    # split(" ") não quebra em \t, então o token inteiro é 'a\tb'
    assert histogram('a\tb a\tb x') == {'a\tb': 2}


def test_r1_palavra_multi_caractere_e_tratada_como_token():
    assert histogram('ab ab c') == {'ab': 2}


# ---------------------------------------------------------------------------
# R1 — Tipo de retorno
# ---------------------------------------------------------------------------

def test_r1_retorno_e_dicionario():
    assert isinstance(histogram('a b'), dict)


def test_r1_retorno_vazio_e_dicionario():
    assert isinstance(histogram(''), dict)


def test_r1_valores_do_dicionario_sao_inteiros():
    resultado = histogram('a a b b')
    assert all(isinstance(v, int) for v in resultado.values())
