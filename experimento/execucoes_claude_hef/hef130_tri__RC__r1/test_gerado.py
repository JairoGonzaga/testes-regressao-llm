import pytest
from alvo import tri


# ---------------------------------------------------------------------------
# R1 — Caso base: n == 0 retorna [1] (ramo `if n == 0`)
# ---------------------------------------------------------------------------

def test_r1_n_zero_retorna_lista_com_um():
    assert tri(0) == [1]


def test_r1_n_zero_retorna_lista_de_tamanho_um():
    assert len(tri(0)) == 1


# ---------------------------------------------------------------------------
# R1 — Valores iniciais: tri(1) = 3 (laço inicial com my_tri = [1, 3])
# ---------------------------------------------------------------------------

def test_r1_n_um_retorna_um_e_tres():
    assert tri(1) == [1, 3]


def test_r1_n_um_tamanho_dois():
    assert len(tri(1)) == 2


def test_r1_primeiro_elemento_sempre_um():
    assert tri(5)[0] == 1


def test_r1_segundo_elemento_sempre_tres():
    assert tri(5)[1] == 3


# ---------------------------------------------------------------------------
# R1 — Ramo par: `if i % 2 == 0` -> i / 2 + 1
# ---------------------------------------------------------------------------

def test_r1_ramo_par_n_dois():
    # tri(2) = 1 + 2/2 = 2
    assert tri(2) == [1, 3, 2.0]


def test_r1_ramo_par_n_quatro_valor():
    # tri(4) = 1 + 4/2 = 3
    assert tri(4)[4] == 3.0


def test_r1_ramo_par_valores_sequencia_ate_seis():
    resultado = tri(6)
    assert resultado[2] == 2.0
    assert resultado[4] == 3.0
    assert resultado[6] == 4.0


def test_r1_ramo_par_retorna_float():
    # i / 2 em Python 3 produz float
    assert isinstance(tri(2)[2], float)


# ---------------------------------------------------------------------------
# R1 — Ramo ímpar: `else` -> my_tri[i-1] + my_tri[i-2] + (i + 3) / 2
# ---------------------------------------------------------------------------

def test_r1_ramo_impar_n_tres_exemplo_do_enunciado():
    # Exemplo da docstring: tri(3) = [1, 3, 2, 8]
    assert tri(3) == [1, 3, 2.0, 8.0]


def test_r1_ramo_impar_n_tres_valor_final():
    assert tri(3)[3] == 8.0


def test_r1_ramo_impar_n_cinco():
    # tri(5) = tri(4) + tri(3) + (5+3)/2 = 3 + 8 + 4 = 15
    assert tri(5)[5] == 15.0


def test_r1_ramo_impar_n_sete():
    # tri(7) = tri(6) + tri(5) + (7+3)/2 = 4 + 15 + 5 = 24
    assert tri(7)[7] == 24.0


def test_r1_ramo_impar_retorna_float():
    assert isinstance(tri(3)[3], float)


# ---------------------------------------------------------------------------
# R1 — Sequência completa (fixação de comportamento)
# ---------------------------------------------------------------------------

def test_r1_sequencia_completa_n_dois():
    assert tri(2) == [1, 3, 2.0]


def test_r1_sequencia_completa_n_quatro():
    assert tri(4) == [1, 3, 2.0, 8.0, 3.0]


def test_r1_sequencia_completa_n_cinco():
    assert tri(5) == [1, 3, 2.0, 8.0, 3.0, 15.0]


def test_r1_sequencia_completa_n_seis():
    assert tri(6) == [1, 3, 2.0, 8.0, 3.0, 15.0, 4.0]


# ---------------------------------------------------------------------------
# R1 — Tamanho da lista: deve ter n + 1 elementos (range(2, n + 1))
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("n", [1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
def test_r1_tamanho_da_lista_e_n_mais_um(n):
    assert len(tri(n)) == n + 1


def test_r1_limite_inferior_range_n_dois_gera_tres_elementos():
    # Menor valor que entra no laço (i = 2)
    assert len(tri(2)) == 3


def test_r1_limite_n_um_nao_entra_no_laco():
    # range(2, 2) é vazio: lista permanece [1, 3]
    assert tri(1) == [1, 3]


# ---------------------------------------------------------------------------
# R1 — Limites da condição `i % 2 == 0` (par/ímpar nos dois lados)
# ---------------------------------------------------------------------------

def test_r1_limite_fronteira_par_ate_impar_n_dois_e_tres():
    resultado = tri(3)
    assert resultado[2] == 2.0  # i=2, par
    assert resultado[3] == 8.0  # i=3, ímpar


def test_r1_limite_fronteira_impar_ate_par_n_tres_e_quatro():
    resultado = tri(4)
    assert resultado[3] == 8.0  # i=3, ímpar
    assert resultado[4] == 3.0  # i=4, par


def test_r1_limite_primeiro_impar_apos_base():
    # i=3 é o primeiro índice do ramo ímpar após a base
    assert tri(3)[3] == 8.0


# ---------------------------------------------------------------------------
# R1 — Entradas inválidas / fora do domínio (comportamento atual)
# ---------------------------------------------------------------------------

def test_r1_n_negativo_retorna_lista_com_um_e_tres():
    # range(2, n+1) com n < 0 é vazio: retorna [1, 3]
    assert tri(-1) == [1, 3]


def test_r1_n_negativo_grande_retorna_lista_inicial():
    assert tri(-10) == [1, 3]


def test_r1_n_float_levanta_erro():
    # range não aceita float
    with pytest.raises(TypeError):
        tri(2.0)


def test_r1_n_string_levanta_erro():
    with pytest.raises(TypeError):
        tri("3")


def test_r1_n_none_levanta_erro():
    with pytest.raises(TypeError):
        tri(None)
