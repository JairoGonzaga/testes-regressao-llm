import pytest
from alvo import iscube


# R1 — Comportamento principal: retorna True se o inteiro for o cubo de algum inteiro.

@pytest.mark.parametrize("valor", [1, -1, 64, 0, 8, -8, 27, -27, 1000, -1000])
def test_r1_cubo_perfeito_retorna_true(valor):
    # Exemplos da docstring: iscube(1), iscube(-1), iscube(64), iscube(0)
    assert iscube(valor) is True


@pytest.mark.parametrize("valor", [2, 180, 3, 9, 10, 63, 65, -2, -180])
def test_r1_nao_cubo_retorna_false(valor):
    # Exemplos da docstring: iscube(2) e iscube(180) são False
    assert iscube(valor) is False


# R1 — Valores-limite em torno de cubos perfeitos (fronteiras).

@pytest.mark.parametrize("valor", [63, 65, 7, 9, -7, -9, 124, 126])
def test_r1_fronteiras_proximas_de_cubos_retornam_false(valor):
    # Valores imediatamente antes e depois de cubos perfeitos não são cubos.
    assert iscube(valor) is False


@pytest.mark.parametrize("valor", [0, 1, -1])
def test_r1_limites_triviais_sao_cubos(valor):
    # Zero e as unidades positiva e negativa são cubos perfeitos.
    assert iscube(valor) is True
