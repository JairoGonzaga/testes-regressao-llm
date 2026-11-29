# quantiles

Divide uma amostra de dados em `n` intervalos de mesma probabilidade e devolve os
pontos de corte entre eles (quartis, decis, percentis…).

Notação: `x1 ≤ x2 ≤ … ≤ xL` são os dados ORDENADOS (L = quantidade de dados) e
`i = 1, 2, …, n−1` é o índice de cada ponto de corte.

## Regras

- **R1** — Retorna uma lista com exatamente `n − 1` pontos de corte, em ordem de `i`.
  `data` pode ser qualquer iterável; a ordem original dos dados não importa (são
  ordenados antes). Com `n = 1` a lista é vazia.
- **R2** — Se `n < 1`, levanta `StatisticsError`. Essa verificação vem antes de
  qualquer outra.
- **R3** — Se houver menos de 2 dados (L < 2), levanta `StatisticsError`.
- **R4** — Método `"exclusive"` (padrão; os dados são tratados como amostra): o ponto
  `i` fica na posição `p = i·(L+1)/n`. Com `j = parte inteira de p`, limitada ao
  intervalo `1..L−1`, o valor é `xj + (p − j)·(x(j+1) − xj)`. Quando `p < 1` ou
  `p > L`, isso extrapola a reta pelos dois primeiros (ou dois últimos) dados.
  Exemplo: `quantiles([1, 2, 3, 4], n=4)` → `[1.25, 2.5, 3.75]`.
- **R5** — Método `"inclusive"` (dados tratados como população; o mínimo é o
  percentil 0 e o máximo o percentil 100): o ponto `i` fica na posição
  `p = 1 + i·(L−1)/n`, com `j = parte inteira de p` e o mesmo valor
  `xj + (p − j)·(x(j+1) − xj)`. Exemplo: `quantiles([1, 2, 3, 4], n=4, method="inclusive")`
  → `[1.75, 2.5, 3.25]`.
- **R6** — Qualquer outro valor de `method` levanta `ValueError`.
- **R7** — Os pontos são calculados com divisão real: para dados inteiros ou float o
  resultado é sempre `float` (ex.: `2.0`, não `2`).

## Fora do escopo

- Dados não numéricos ou misturas de tipos (Fraction, Decimal).
- Valores não finitos (`nan`, `inf`) nos dados.
