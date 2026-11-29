import pytest
from alvo import search


# ---------------------------------------------------------------------------
# R1 - Exemplos da docstring
# ---------------------------------------------------------------------------

def test_r1_exemplo_docstring_1():
    assert search([4, 1, 2, 2, 3, 1]) == 2


def test_r1_exemplo_docstring_2():
    assert search([1, 2, 2, 3, 3, 3, 4, 4, 4]) == 3


def test_r1_exemplo_docstring_3_sem_resposta_retorna_menos_um():
    assert search([5, 5, 4, 4, 4]) == -1


# ---------------------------------------------------------------------------
# R1 - Caminhos e valores-limite do código
# ---------------------------------------------------------------------------

def test_r1_lista_com_um_unico_elemento_1_retorna_1():
    # frq[1] == 1 >= 1 -> ans = 1
    assert search([1]) == 1


def test_r1_lista_com_um_unico_elemento_maior_que_1_retorna_menos_um():
    # Apenas frq[2] == 1 < 2 -> nenhum candidato
    assert search([2]) == -1


def test_r1_lista_com_um_unico_elemento_grande_retorna_menos_um():
    assert search([10]) == -1


def test_r1_frequencia_exatamente_igual_ao_valor_e_aceita():
    # Limite: frequency == valor (>=, inclui igualdade)
    assert search([3, 3, 3]) == 3


def test_r1_frequencia_uma_abaixo_do_valor_e_rejeitada():
    # Limite: frequency == valor - 1
    assert search([3, 3]) == -1


def test_r1_frequencia_uma_acima_do_valor_e_aceita():
    # Limite: frequency == valor + 1
    assert search([2, 2, 2]) == 2


def test_r1_retorna_maior_inteiro_quando_ha_varios_candidatos():
    # 1 aparece 1x (>=1), 2 aparece 2x (>=2): deve retornar o maior, 2
    assert search([1, 2, 2]) == 2


def test_r1_candidatos_fora_de_ordem_retorna_maior():
    # Maior candidato aparece antes de menores na lista
    assert search([3, 3, 3, 2, 2, 1]) == 3


def test_r1_candidato_maior_com_frequencia_insuficiente_e_ignorado():
    # 4 aparece 3x (<4), não é candidato; 2 aparece 2x (>=2) -> 2
    assert search([4, 4, 4, 2, 2]) == 2


def test_r1_zero_nao_e_candidato_mesmo_que_apareca():
    # Código não considera o índice 0 (range começa em 1)
    assert search([0, 0, 0, 1]) == 1


def test_r1_somente_zeros_retorna_menos_um():
    assert search([0, 0, 0]) == -1


def test_r1_sem_candidatos_com_varios_valores_retorna_menos_um():
    assert search([2, 3, 4, 5]) == -1


def test_r1_todos_os_elementos_iguais_a_1_retorna_1():
    assert search([1, 1, 1, 1]) == 1


def test_r1_valor_1_com_frequencia_2_ainda_retorna_1_se_unico_candidato():
    # 1 aparece 2x (>=1), 2 aparece 1x (<2) -> 1
    assert search([1, 1, 2]) == 1


def test_r1_lista_com_muitas_repeticoes_de_valor_pequeno():
    assert search([7] * 7) == 7


def test_r1_lista_com_muitas_repeticoes_de_valor_maior_que_frequencia():
    assert search([7] * 6) == -1


def test_r1_ordem_dos_elementos_nao_altera_resultado():
    assert search([2, 1, 2]) == search([1, 2, 2]) == 2


def test_r1_lista_com_repeticao_mista_retorna_maior_valido():
    # 1 (freq 1 ok), 2 (freq 3 ok), 3 (freq 2 <3 não), 5 (freq 1 não) -> 2
    assert search([1, 2, 2, 2, 3, 3, 5]) == 2


# ---------------------------------------------------------------------------
# Entradas inválidas (comportamento atual do código)
# ---------------------------------------------------------------------------

def test_r1_lista_vazia_levanta_value_error():
    # max() de sequência vazia levanta ValueError
    with pytest.raises(ValueError):
        search([])




def test_r1_lista_com_negativo_e_positivo_ignora_negativo_na_resposta():
    # -1 é contado em frq[-1] (último índice); 1 é candidato válido
    assert search([1, -1]) == 1


def test_r1_elemento_nao_inteiro_levanta_type_error():
    with pytest.raises(TypeError):
        search([1, "2"])


# ---- testes adicionais (rodada 1) ----
import pytest
from alvo import search


def test_r1_incremento_unitario_frequencia_2_nao_vira_4_para_valor_2():
    # Com incremento 2, a contagem de 2 seria 4 (>=2) e retornaria 2 indevidamente
    # Real: 2 aparece 1x (<2) -> -1
    assert search([2, 3]) == -1


def test_r1_incremento_unitario_frequencia_3_nao_e_aceita_para_valor_4():
    # Real: 4 aparece 3x (<4) -> -1; com incremento 2 seria 6 (>=4) -> 4
    assert search([4, 4, 4]) == -1


def test_r1_incremento_unitario_valor_1_aparece_uma_vez_retorna_1():
    # Real: 1 aparece 1x (>=1) -> 1; com incremento 2 seria 2 (>=1) -> 1 (mesmo resultado),
    # por isso combinamos com um valor que não deve ser aceito
    assert search([1, 3]) == 1


def test_r1_incremento_unitario_candidato_maior_com_frequencia_exata_menor_que_valor():
    # Real: 5 aparece 4x (<5) -> ignorado; 3 aparece 3x (>=3) -> 3
    # Com incremento 2: 5 teria 8 (>=5) -> resultado 5 (falha)
    assert search([5, 5, 5, 5, 3, 3, 3]) == 3


def test_r1_incremento_unitario_dois_valores_limite_so_um_valido():
    # Real: 2 aparece 2x (>=2) -> válido; 3 aparece 2x (<3) -> inválido -> 2
    # Com incremento 2: 3 teria 4 (>=3) -> resultado 3 (falha)
    assert search([2, 2, 3, 3]) == 2


def test_r1_incremento_unitario_frequencia_exatamente_valor_menos_um():
    # Real: 4 aparece 3x (<4) -> -1; com incremento 2 seria 6 (>=4) -> 4
    assert search([4, 4, 4, 1]) == 1


# ---- testes adicionais (rodada 2) ----
import pytest
from alvo import search


def test_r1_contagem_real_um_nao_atinge_limiar_dois():
    # Real: 2 aparece 1x (<2) -> ignorado -> -1
    # Mutante (+2): 2 teria contagem 2 (>=2) -> retornaria 2
    assert search([2]) == -1


def test_r1_contagem_real_dois_atinge_limiar_dois_sem_dobrar():
    # Real: 2 aparece 2x (>=2) -> 2
    # Mutante (+2): contagem 4 (>=2) -> 2 (mesmo resultado, não detecta sozinho)
    # Combinado com caso abaixo para diferenciar
    assert search([2, 2]) == 2


def test_r1_contagem_real_dois_com_candidato_maior_que_nao_atinge_limiar():
    # Real: 3 aparece 2x (<3) -> ignorado; 2 aparece 2x (>=2) -> 2
    # Mutante (+2): 3 teria contagem 4 (>=3) -> retornaria 3
    assert search([3, 3, 2, 2]) == 2


def test_r1_contagem_real_tres_nao_atinge_limiar_quatro():
    # Real: 4 aparece 3x (<4) -> -1
    # Mutante (+2): contagem 6 (>=4) -> 4
    assert search([4, 4, 4]) == -1


def test_r1_contagem_real_cinco_nao_atinge_limiar_seis():
    # Real: 6 aparece 5x (<6) -> -1
    # Mutante (+2): contagem 10 (>=6) -> 6
    assert search([6, 6, 6, 6, 6]) == -1


def test_r1_contagem_real_seis_atinge_limiar_seis():
    # Real: 6 aparece 6x (>=6) -> 6
    # Mutante (+2): contagem 12 (>=6) -> 6 (mesmo resultado)
    assert search([6] * 6) == 6


def test_r1_contagem_real_um_com_candidato_dois_que_nao_atinge():
    # Real: 1 aparece 1x (>=1) -> 1; 2 aparece 1x (<2) -> ignorado -> 1
    # Mutante (+2): 2 teria contagem 2 (>=2) -> retornaria 2
    assert search([1, 2]) == 1


def test_r1_contagem_real_dois_com_terceiro_valor_fora_do_limiar():
    # Real: 2 aparece 2x (>=2) -> 2; 4 aparece 3x (<4) -> ignorado -> 2
    # Mutante (+2): 4 teria contagem 6 (>=4) -> retornaria 4
    assert search([2, 2, 4, 4, 4]) == 2


def test_r1_contagem_real_quatro_nao_atinge_limiar_cinco():
    # Real: 5 aparece 4x (<5) -> -1
    # Mutante (+2): contagem 8 (>=5) -> 5
    assert search([5, 5, 5, 5]) == -1
