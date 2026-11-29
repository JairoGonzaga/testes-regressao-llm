"""Divide os mutantes de cada tarefa em duas metades disjuntas e fixas:

  - "retorno":   o agente do cenário de regressão (RC) pode rodar seus testes contra eles e
                 receber de volta quais sobreviveram;
  - "avaliacao": usados só para medir o mutation score final (nenhum agente os vê).

A divisão usa TODOS os mutantes (inclusive os marcados como equivalentes), para que o agente
não receba nenhuma informação derivada do gabarito. Ordena por crc32("<tarefa>:<mutante>") e
alterna: posições pares → avaliação, ímpares → retorno (a avaliação fica com a metade maior).
"""

import zlib


def dividir(nome_tarefa: str, nomes_mutantes) -> dict:
    ordem = sorted(nomes_mutantes, key=lambda m: (zlib.crc32(f"{nome_tarefa}:{m}".encode()), m))
    return {m: ("avaliacao" if i % 2 == 0 else "retorno") for i, m in enumerate(ordem)}


def metade(funcao, qual: str) -> list:
    """Caminhos dos mutantes da metade pedida ("retorno" ou "avaliacao")."""
    caminhos = {p.stem: p for p in funcao.mutantes}
    d = dividir(funcao.nome, caminhos)
    return [caminhos[m] for m in sorted(caminhos) if d[m] == qual]
