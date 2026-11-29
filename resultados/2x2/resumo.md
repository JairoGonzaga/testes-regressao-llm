# Desenho 2×2 — A × AF × RS × RA × RC (claude-haiku-5-5)

116 tarefas do HumanEvalFix com todas as condições, 592 execuções. Média por tarefa (das repetições); IC 95% por bootstrap sobre tarefas (semente 20261127).

Fora da análise por faltar alguma condição: hef110_exchange, hef127_intersection, hef128_prod_signs, hef143_words_in_sentence.

| Métrica | A | AF | RS | RA | RC |
|---|---|---|---|---|---|
| Sucesso (pega o bug, 0 falso alarme) | 81.0% [73.3%–87.9%] | 94.8% [90.5%–98.3%] | 58.6% [50.0%–67.2%] | 96.6% [93.1%–99.1%] | 96.6% [93.1%–99.1%] |
| Detecção do bug humano | 94.0% [89.6%–98.3%] | 94.8% [90.5%–98.3%] | 96.6% [93.1%–99.1%] | 96.6% [93.1%–99.1%] | 96.6% [93.1%–99.1%] |
| Mutation score (metade de avaliação) | 93.9% [89.3%–97.9%] | 94.9% [90.5%–98.5%] | 96.3% [92.7%–99.1%] | 96.3% [92.7%–99.1%] | 96.3% [92.7%–99.1%] |
| Mutation score (todos os mutantes) | 93.9% [89.2%–97.8%] | 94.8% [90.5%–98.5%] | 96.3% [92.5%–99.1%] | 96.3% [92.5%–99.1%] | 96.3% [92.7%–99.1%] |
| Execuções com falso alarme | 13.6% [7.3%–20.0%] | 0.0% [0.0%–0.0%] | 39.3% [30.4%–48.2%] | 0.0% [0.0%–0.0%] | 0.0% [0.0%–0.0%] |
| Execuções utilizáveis | 94.8% [90.5%–98.3%] | 95.7% [91.4%–99.1%] | 96.6% [93.1%–99.1%] | 96.6% [93.1%–99.1%] | 96.6% [93.1%–99.1%] |
| Nº de testes | 12.1 [11.1–13.0] | 12.0 [11.1–12.9] | 27.1 [25.2–29.0] | 25.9 [24.2–27.7] | 27.8 [25.8–30.0] |

## Diferenças pareadas (por tarefa)

p de Wilcoxon (pares com diferença zero descartados); p Holm ajusta dentro de cada métrica pelas 5 comparações.

| Métrica | Comparação | Diferença [IC 95%] | p | p Holm | tarefas melhor / igual / pior |
|---|---|---|---|---|---|
| Sucesso (pega o bug, 0 falso alarme) | AF-A | +13.8 p.p. [+7.8 p.p. a +19.8 p.p.] | 6.33e-05 | 0.000253 | 16 / 100 / 0 |
| Sucesso (pega o bug, 0 falso alarme) | RS-A | -22.4 p.p. [-32.8 p.p. a -12.1 p.p.] | 8.87e-05 | 0.000266 | 9 / 72 / 35 |
| Sucesso (pega o bug, 0 falso alarme) | RA-RS | +37.9 p.p. [+29.3 p.p. a +46.6 p.p.] | 3.28e-11 | 1.64e-10 | 44 / 72 / 0 |
| Sucesso (pega o bug, 0 falso alarme) | RA-AF | +1.7 p.p. [-3.4 p.p. a +6.9 p.p.] | 0.527 | 1 | 6 / 106 / 4 |
| Sucesso (pega o bug, 0 falso alarme) | RC-RA | +0.0 p.p. [-4.3 p.p. a +4.3 p.p.] | 1 | 1 | 3 / 110 / 3 |
| Detecção do bug humano | AF-A | +0.9 p.p. [+0.0 p.p. a +2.6 p.p.] | 0.317 | 1 | 1 / 115 / 0 |
| Detecção do bug humano | RS-A | +2.6 p.p. [-2.6 p.p. a +8.6 p.p.] | 0.366 | 1 | 7 / 105 / 4 |
| Detecção do bug humano | RA-RS | +0.0 p.p. [+0.0 p.p. a +0.0 p.p.] | 1 | 1 | 0 / 116 / 0 |
| Detecção do bug humano | RA-AF | +1.7 p.p. [-3.4 p.p. a +6.9 p.p.] | 0.527 | 1 | 6 / 106 / 4 |
| Detecção do bug humano | RC-RA | +0.0 p.p. [-4.3 p.p. a +4.3 p.p.] | 1 | 1 | 3 / 110 / 3 |
| Mutation score (metade de avaliação) | AF-A | +0.9 p.p. [+0.0 p.p. a +2.8 p.p.] | 0.317 | 1 | 1 / 108 / 0 |
| Mutation score (metade de avaliação) | RS-A | +2.4 p.p. [-3.4 p.p. a +8.1 p.p.] | 0.397 | 1 | 9 / 96 / 4 |
| Mutation score (metade de avaliação) | RA-RS | +0.0 p.p. [+0.0 p.p. a +0.0 p.p.] | 1 | 1 | 0 / 109 / 0 |
| Mutation score (metade de avaliação) | RA-AF | +1.5 p.p. [-3.9 p.p. a +6.8 p.p.] | 0.564 | 1 | 8 / 97 / 4 |
| Mutation score (metade de avaliação) | RC-RA | +0.0 p.p. [-4.6 p.p. a +4.6 p.p.] | 1 | 1 | 3 / 103 / 3 |
| Mutation score (todos os mutantes) | AF-A | +0.9 p.p. [+0.0 p.p. a +2.8 p.p.] | 0.317 | 1 | 1 / 108 / 0 |
| Mutation score (todos os mutantes) | RS-A | +2.4 p.p. [-3.1 p.p. a +8.0 p.p.] | 0.246 | 1 | 11 / 93 / 5 |
| Mutation score (todos os mutantes) | RA-RS | +0.0 p.p. [+0.0 p.p. a +0.0 p.p.] | 1 | 1 | 0 / 109 / 0 |
| Mutation score (todos os mutantes) | RA-AF | +1.4 p.p. [-3.7 p.p. a +6.9 p.p.] | 0.37 | 1 | 10 / 94 / 5 |
| Mutation score (todos os mutantes) | RC-RA | +0.1 p.p. [-4.5 p.p. a +4.6 p.p.] | 0.928 | 1 | 4 / 102 / 3 |
| Execuções com falso alarme | AF-A | -13.6 p.p. [-20.9 p.p. a -7.3 p.p.] | 0.000108 | 0.000323 | 0 / 95 / 15 |
| Execuções com falso alarme | RS-A | +25.5 p.p. [+15.1 p.p. a +35.8 p.p.] | 9.05e-06 | 3.62e-05 | 32 / 69 / 5 |
| Execuções com falso alarme | RA-RS | -39.3 p.p. [-48.2 p.p. a -30.4 p.p.] | 3.28e-11 | 1.64e-10 | 0 / 68 / 44 |
| Execuções com falso alarme | RA-AF | +0.0 p.p. [+0.0 p.p. a +0.0 p.p.] | 1 | 1 | 0 / 107 / 0 |
| Execuções com falso alarme | RC-RA | +0.0 p.p. [+0.0 p.p. a +0.0 p.p.] | 1 | 1 | 0 / 109 / 0 |
| Execuções utilizáveis | AF-A | +0.9 p.p. [+0.0 p.p. a +2.6 p.p.] | 0.317 | 1 | 1 / 115 / 0 |
| Execuções utilizáveis | RS-A | +1.7 p.p. [-3.4 p.p. a +6.9 p.p.] | 0.527 | 1 | 6 / 106 / 4 |
| Execuções utilizáveis | RA-RS | +0.0 p.p. [+0.0 p.p. a +0.0 p.p.] | 1 | 1 | 0 / 116 / 0 |
| Execuções utilizáveis | RA-AF | +0.9 p.p. [-4.3 p.p. a +6.0 p.p.] | 0.739 | 1 | 5 / 107 / 4 |
| Execuções utilizáveis | RC-RA | +0.0 p.p. [-4.3 p.p. a +4.3 p.p.] | 1 | 1 | 3 / 110 / 3 |
| Nº de testes | AF-A | -0.1 [-0.2 a +0.2] | 0.00469 | 0.00937 | 1 / 100 / 15 |
| Nº de testes | RS-A | +15.0 [+13.3 a +16.9] | 4.06e-19 | 2.03e-18 | 111 / 0 / 5 |
| Nº de testes | RA-RS | -1.1 [-1.8 a -0.6] | 4e-09 | 1.2e-08 | 0 / 72 / 44 |
| Nº de testes | RA-AF | +14.0 [+12.4 a +15.7] | 6.16e-19 | 2.46e-18 | 111 / 0 / 5 |
| Nº de testes | RC-RA | +1.9 [-0.0 a +3.7] | 0.0159 | 0.0159 | 64 / 7 / 45 |

## Custo (tokens medidos × US$ 0.10 / 0.50 por 1M de entrada / saída)

| Condição | Execuções | Tokens entrada | Tokens saída | Chamadas/execução | US$ |
|---|---|---|---|---|---|
| A | 120 | 99,837 | 117,735 | 1.00 | 0.069 |
| AF | 120 | 99,837 | 117,735 | 1.00 | 0.069 |
| RS | 118 | 132,773 | 227,039 | 1.00 | 0.127 |
| RA | 118 | 132,773 | 227,039 | 1.00 | 0.127 |
| RC | 116 | 248,072 | 248,769 | 1.22 | 0.149 |
| **Total** | 592 | 713,292 | 938,317 | | 0.540 |

## Rodadas de regressão

- RA: média 0.00 rodadas; distribuição {0: 118}
- RC: média 0.22 rodadas; distribuição {0: 103, 1: 1, 2: 12}

## Decomposição 2×2 (por tarefa)

Efeito principal = média das duas diferenças simples; interação = quanto o filtro vale a mais (ou a menos) quando o modelo vê o código. p de Wilcoxon, sem ajuste.

| Métrica | Efeito | Diferença [IC 95%] | p | tarefas melhor / igual / pior |
|---|---|---|---|---|
| Sucesso | ver o código (média de RS−A e RA−AF) | -10.3 p.p. [-16.8 p.p. a -3.9 p.p.] | 0.0045 | 12 / 69 / 35 |
| Sucesso | filtrar (média de AF−A e RA−RS) | +25.9 p.p. [+20.3 p.p. a +31.9 p.p.] | 4.61e-11 | 50 / 66 / 0 |
| Sucesso | interação ((RA−RS) − (AF−A)) | +24.1 p.p. [+14.6 p.p. a +33.6 p.p.] | 9.55e-06 | 34 / 76 / 6 |
| Detecção | ver o código (média de RS−A e RA−AF) | +2.2 p.p. [-3.4 p.p. a +7.8 p.p.] | 0.496 | 7 / 105 / 4 |
| Detecção | filtrar (média de AF−A e RA−RS) | +0.4 p.p. [+0.0 p.p. a +1.3 p.p.] | 0.317 | 1 / 115 / 0 |
| Detecção | interação ((RA−RS) − (AF−A)) | -0.9 p.p. [-2.6 p.p. a +0.0 p.p.] | 0.317 | 0 / 115 / 1 |
| MS (metade de avaliação) | ver o código (média de RS−A e RA−AF) | +1.9 p.p. [-3.6 p.p. a +7.3 p.p.] | 0.49 | 9 / 96 / 4 |
| MS (metade de avaliação) | filtrar (média de AF−A e RA−RS) | +0.5 p.p. [+0.0 p.p. a +1.4 p.p.] | 0.317 | 1 / 108 / 0 |
| MS (metade de avaliação) | interação ((RA−RS) − (AF−A)) | -0.9 p.p. [-2.8 p.p. a +0.0 p.p.] | 0.317 | 0 / 108 / 1 |
| Execuções com falso alarme | ver o código (média de RS−A e RA−AF) | +12.7 p.p. [+7.5 p.p. a +17.9 p.p.] | 9.05e-06 | 32 / 69 / 5 |
| Execuções com falso alarme | filtrar (média de AF−A e RA−RS) | -26.9 p.p. [-33.5 p.p. a -20.8 p.p.] | 1.97e-10 | 0 / 59 / 47 |
| Execuções com falso alarme | interação ((RA−RS) − (AF−A)) | -25.5 p.p. [-35.8 p.p. a -15.1 p.p.] | 9.05e-06 | 5 / 69 / 32 |

## RC só onde houve retorno (13 execuções em 13 tarefas)

Compara, na MESMA execução, a suíte da rodada 0 (já filtrada, igual a uma RA) com a final. Média por tarefa; p de Wilcoxon.

| Métrica | Rodada 0 | Final | Diferença [IC 95%] | p | tarefas melhor / igual / pior |
|---|---|---|---|---|---|
| Sucesso | 100.0% | 100.0% | +0.0 p.p. [+0.0 p.p. a +0.0 p.p.] | 1 | 0 / 13 / 0 |
| Detecção | 100.0% | 100.0% | +0.0 p.p. [+0.0 p.p. a +0.0 p.p.] | 1 | 0 / 13 / 0 |
| MS (metade de avaliação) | 100.0% | 100.0% | +0.0 p.p. [+0.0 p.p. a +0.0 p.p.] | 1 | 0 / 13 / 0 |
| Execuções com falso alarme | 0.0% | 0.0% | +0.0 p.p. [+0.0 p.p. a +0.0 p.p.] | 1 | 0 / 13 / 0 |
| Nº de testes | 26.6 | 37.5 | +10.8 [+7.6 a +14.1] | 0.000488 | 12 / 1 / 0 |
