# Métrica geral — A × B × B2 × B3 × RA × RC (claude-haiku-5-5, metade teste2)

74 tarefas do HumanEvalFix com todas as condições, 1332 execuções. Média por tarefa (das repetições); IC 95% por bootstrap sobre tarefas (semente 20261127).

**2 execuções sem resultado.json** (contadas como não utilizáveis).

| Métrica | A | B | B2 | B3 | RA | RC |
|---|---|---|---|---|---|---|
| Sucesso (pega o bug, 0 falso alarme) | 77.0% [68.9%–84.2%] | 62.2% [53.6%–70.7%] | 37.8% [28.8%–46.8%] | 74.3% [64.9%–82.9%] | 97.7% [95.0%–99.5%] | 98.2% [95.9%–100.0%] |
| Detecção do bug humano | 95.5% [91.9%–98.2%] | 91.4% [85.1%–96.8%] | 94.1% [89.2%–98.2%] | 97.7% [95.0%–100.0%] | 97.7% [95.0%–99.5%] | 98.2% [95.9%–100.0%] |
| Mutation score (metade de avaliação) | 95.7% [92.4%–98.4%] | 91.5% [85.2%–96.8%] | 93.6% [88.5%–97.8%] | 98.3% [95.6%–100.0%] | 97.5% [94.8%–99.5%] | 98.0% [95.5%–99.9%] |
| Mutation score (todos os mutantes) | 95.6% [92.3%–98.1%] | 91.8% [85.7%–96.9%] | 93.9% [88.9%–98.1%] | 98.7% [96.4%–100.0%] | 97.3% [94.7%–99.5%] | 98.1% [95.7%–99.9%] |
| Execuções com falso alarme | 20.0% [12.8%–27.9%] | 36.5% [27.9%–45.0%] | 60.6% [51.4%–69.9%] | 24.3% [15.8%–33.3%] | 0.0% [0.0%–0.0%] | 0.0% [0.0%–0.0%] |
| Execuções utilizáveis | 96.4% [93.7%–98.6%] | 99.5% [98.6%–100.0%] | 95.0% [90.5%–98.6%] | 99.1% [97.3%–100.0%] | 97.7% [95.0%–99.5%] | 98.2% [95.9%–100.0%] |
| Nº de testes | 13.4 [12.3–14.7] | 9.8 [9.2–10.3] | 20.6 [19.5–21.4] | 20.5 [20.0–21.0] | 27.5 [25.9–29.2] | 28.8 [27.0–30.6] |

## Diferenças pareadas (por tarefa)

p de Wilcoxon (pares com diferença zero descartados); p Holm ajusta dentro de cada métrica pelas 8 comparações.

| Métrica | Comparação | Diferença [IC 95%] | p | p Holm | tarefas melhor / igual / pior |
|---|---|---|---|---|---|
| Sucesso (pega o bug, 0 falso alarme) | B-A | -14.9 p.p. [-23.9 p.p. a -5.9 p.p.] | 0.00127 | 0.00509 | 7 / 43 / 24 |
| Sucesso (pega o bug, 0 falso alarme) | B2-A | -39.2 p.p. [-48.6 p.p. a -29.7 p.p.] | 9.78e-09 | 7.82e-08 | 2 / 24 / 48 |
| Sucesso (pega o bug, 0 falso alarme) | B3-A | -2.7 p.p. [-10.4 p.p. a +5.0 p.p.] | 0.756 | 1 | 13 / 46 / 15 |
| Sucesso (pega o bug, 0 falso alarme) | RA-A | +20.7 p.p. [+13.5 p.p. a +28.8 p.p.] | 6.94e-06 | 4.79e-05 | 26 / 46 / 2 |
| Sucesso (pega o bug, 0 falso alarme) | RC-A | +21.2 p.p. [+13.5 p.p. a +29.3 p.p.] | 6.84e-06 | 4.79e-05 | 26 / 46 / 2 |
| Sucesso (pega o bug, 0 falso alarme) | B2-B | -24.3 p.p. [-32.9 p.p. a -15.3 p.p.] | 2.73e-05 | 0.000136 | 6 / 28 / 40 |
| Sucesso (pega o bug, 0 falso alarme) | B3-B | +12.2 p.p. [+2.3 p.p. a +22.1 p.p.] | 0.00707 | 0.0212 | 26 / 35 / 13 |
| Sucesso (pega o bug, 0 falso alarme) | RC-RA | +0.5 p.p. [-1.4 p.p. a +2.3 p.p.] | 0.655 | 1 | 3 / 69 / 2 |
| Detecção do bug humano | B-A | -4.1 p.p. [-10.8 p.p. a +1.8 p.p.] | 0.177 | 0.883 | 6 / 62 / 6 |
| Detecção do bug humano | B2-A | -1.4 p.p. [-6.8 p.p. a +4.1 p.p.] | 0.653 | 1 | 7 / 60 / 7 |
| Detecção do bug humano | B3-A | +2.3 p.p. [-1.4 p.p. a +5.9 p.p.] | 0.32 | 1 | 8 / 64 / 2 |
| Detecção do bug humano | RA-A | +2.3 p.p. [-0.9 p.p. a +5.4 p.p.] | 0.138 | 0.829 | 7 / 64 / 3 |
| Detecção do bug humano | RC-A | +2.7 p.p. [-0.5 p.p. a +6.3 p.p.] | 0.0616 | 0.448 | 6 / 66 / 2 |
| Detecção do bug humano | B2-B | +2.7 p.p. [-3.6 p.p. a +9.0 p.p.] | 0.448 | 1 | 7 / 63 / 4 |
| Detecção do bug humano | B3-B | +6.3 p.p. [+0.5 p.p. a +13.1 p.p.] | 0.056 | 0.448 | 8 / 64 / 2 |
| Detecção do bug humano | RC-RA | +0.5 p.p. [-1.4 p.p. a +2.3 p.p.] | 0.655 | 1 | 3 / 69 / 2 |
| Mutation score (metade de avaliação) | B-A | -4.2 p.p. [-11.2 p.p. a +2.3 p.p.] | 0.354 | 1 | 7 / 54 / 10 |
| Mutation score (metade de avaliação) | B2-A | -2.1 p.p. [-7.6 p.p. a +3.1 p.p.] | 0.47 | 1 | 7 / 56 / 8 |
| Mutation score (metade de avaliação) | B3-A | +2.6 p.p. [-1.4 p.p. a +6.6 p.p.] | 0.296 | 1 | 8 / 61 / 2 |
| Mutation score (metade de avaliação) | RA-A | +1.8 p.p. [-1.0 p.p. a +4.8 p.p.] | 0.156 | 0.936 | 7 / 60 / 4 |
| Mutation score (metade de avaliação) | RC-A | +2.4 p.p. [-0.5 p.p. a +5.7 p.p.] | 0.0803 | 0.562 | 6 / 62 / 3 |
| Mutation score (metade de avaliação) | B2-B | +2.1 p.p. [-4.1 p.p. a +8.6 p.p.] | 0.489 | 1 | 9 / 57 / 5 |
| Mutation score (metade de avaliação) | B3-B | +6.8 p.p. [+0.8 p.p. a +13.6 p.p.] | 0.0215 | 0.172 | 12 / 57 / 2 |
| Mutation score (metade de avaliação) | RC-RA | +0.5 p.p. [-1.5 p.p. a +2.7 p.p.] | 0.667 | 1 | 4 / 63 / 4 |
| Mutation score (todos os mutantes) | B-A | -3.7 p.p. [-10.5 p.p. a +2.5 p.p.] | 0.348 | 1 | 7 / 53 / 11 |
| Mutation score (todos os mutantes) | B2-A | -1.7 p.p. [-7.1 p.p. a +3.5 p.p.] | 0.667 | 1 | 7 / 56 / 8 |
| Mutation score (todos os mutantes) | B3-A | +3.1 p.p. [-0.5 p.p. a +6.9 p.p.] | 0.0655 | 0.458 | 9 / 60 / 2 |
| Mutation score (todos os mutantes) | RA-A | +1.8 p.p. [-1.2 p.p. a +4.9 p.p.] | 0.179 | 0.897 | 8 / 58 / 5 |
| Mutation score (todos os mutantes) | RC-A | +2.5 p.p. [-0.4 p.p. a +5.8 p.p.] | 0.0811 | 0.487 | 7 / 61 / 3 |
| Mutation score (todos os mutantes) | B2-B | +2.1 p.p. [-3.9 p.p. a +8.6 p.p.] | 0.351 | 1 | 11 / 55 / 5 |
| Mutation score (todos os mutantes) | B3-B | +6.8 p.p. [+1.2 p.p. a +13.3 p.p.] | 0.0144 | 0.115 | 13 / 56 / 2 |
| Mutation score (todos os mutantes) | RC-RA | +0.7 p.p. [-1.4 p.p. a +2.8 p.p.] | 0.518 | 1 | 5 / 63 / 3 |
| Execuções com falso alarme | B-A | +16.4 p.p. [+7.9 p.p. a +25.2 p.p.] | 0.00201 | 0.00806 | 25 / 43 / 6 |
| Execuções com falso alarme | B2-A | +40.0 p.p. [+30.3 p.p. a +49.8 p.p.] | 2.29e-08 | 1.83e-07 | 46 / 24 / 2 |
| Execuções com falso alarme | B3-A | +4.3 p.p. [-3.4 p.p. a +12.2 p.p.] | 0.179 | 0.357 | 15 / 48 / 11 |
| Execuções com falso alarme | RA-A | -20.0 p.p. [-27.7 p.p. a -12.8 p.p.] | 1.49e-05 | 0.000104 | 0 / 50 / 24 |
| Execuções com falso alarme | RC-A | -20.0 p.p. [-27.9 p.p. a -13.1 p.p.] | 1.49e-05 | 0.000104 | 0 / 50 / 24 |
| Execuções com falso alarme | B2-B | +23.1 p.p. [+13.9 p.p. a +32.4 p.p.] | 2.46e-05 | 0.000123 | 39 / 27 / 6 |
| Execuções com falso alarme | B3-B | -12.2 p.p. [-22.5 p.p. a -2.3 p.p.] | 0.116 | 0.347 | 13 / 35 / 26 |
| Execuções com falso alarme | RC-RA | +0.0 p.p. [+0.0 p.p. a +0.0 p.p.] | 1 | 1 | 0 / 74 / 0 |
| Execuções utilizáveis | B-A | +3.2 p.p. [+0.9 p.p. a +5.9 p.p.] | 0.0196 | 0.157 | 6 / 68 / 0 |
| Execuções utilizáveis | B2-A | -1.4 p.p. [-6.3 p.p. a +3.2 p.p.] | 0.626 | 1 | 6 / 62 / 6 |
| Execuções utilizáveis | B3-A | +2.7 p.p. [-0.5 p.p. a +5.9 p.p.] | 0.124 | 0.686 | 7 / 66 / 1 |
| Execuções utilizáveis | RA-A | +1.4 p.p. [-1.4 p.p. a +4.1 p.p.] | 0.261 | 1 | 6 / 65 / 3 |
| Execuções utilizáveis | RC-A | +1.8 p.p. [-0.9 p.p. a +5.0 p.p.] | 0.114 | 0.686 | 5 / 67 / 2 |
| Execuções utilizáveis | B2-B | -4.5 p.p. [-8.6 p.p. a -1.4 p.p.] | 0.026 | 0.182 | 0 / 68 / 6 |
| Execuções utilizáveis | B3-B | -0.5 p.p. [-2.7 p.p. a +1.4 p.p.] | 0.655 | 1 | 1 / 72 / 1 |
| Execuções utilizáveis | RC-RA | +0.5 p.p. [-1.4 p.p. a +2.3 p.p.] | 0.655 | 1 | 3 / 69 / 2 |
| Nº de testes | B-A | -3.7 [-4.9 a -2.6] | 8.9e-10 | 2.67e-09 | 9 / 1 / 64 |
| Nº de testes | B2-A | +7.1 [+5.6 a +8.6] | 2.72e-09 | 5.43e-09 | 64 / 0 / 10 |
| Nº de testes | B3-A | +7.1 [+5.7 a +8.4] | 5.15e-10 | 2.06e-09 | 66 / 0 / 8 |
| Nº de testes | RA-A | +14.1 [+12.8 a +15.5] | 7.72e-14 | 6.17e-13 | 74 / 0 / 0 |
| Nº de testes | RC-A | +15.4 [+13.7 a +17.1] | 1.31e-13 | 7.21e-13 | 73 / 0 / 1 |
| Nº de testes | B2-B | +10.8 [+9.8 a +11.6] | 1.2e-13 | 7.21e-13 | 71 / 0 / 3 |
| Nº de testes | B3-B | +10.8 [+10.1 a +11.4] | 8.01e-14 | 6.17e-13 | 73 / 0 / 1 |
| Nº de testes | RC-RA | +1.3 [-0.0 a +2.6] | 0.109 | 0.109 | 39 / 1 / 34 |

## Custo (tokens medidos × US$ 0.10 / 0.50 por 1M de entrada / saída)

| Condição | Execuções | Tokens entrada | Tokens saída | Chamadas/execução | US$ |
|---|---|---|---|---|---|
| A | 222 | 187,470 | 228,410 | 1.00 | 0.133 |
| B | 222 | 346,849 | 273,424 | 1.13 | 0.171 |
| B2 | 222 | 612,521 | 624,707 | 1.26 | 0.374 |
| B3 | 222 | 680,845 | 584,350 | 3.37 | 0.360 |
| RA | 222 | 256,551 | 451,158 | 1.00 | 0.251 |
| RC | 222 | 527,833 | 526,094 | 1.26 | 0.316 |
| **Total** | 1332 | 2,612,069 | 2,688,143 | | 1.605 |

## Rodadas de regressão

- RA: média 0.00 rodadas; distribuição {0: 222}
- RC: média 0.26 rodadas; distribuição {0: 191, 1: 5, 2: 26}
