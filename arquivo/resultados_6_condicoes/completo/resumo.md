# Métrica geral — A × B × B2 × B3 × RA × RC (claude-haiku-5-5)

149 tarefas do HumanEvalFix com todas as condições, 2682 execuções. Média por tarefa (das repetições); IC 95% por bootstrap sobre tarefas (semente 20261127).

**5 execuções sem resultado.json** (contadas como não utilizáveis).

| Métrica | A | B | B2 | B3 | RA | RC |
|---|---|---|---|---|---|---|
| Sucesso (pega o bug, 0 falso alarme) | 78.7% [73.4%–83.7%] | 68.2% [62.2%–74.0%] | 38.9% [32.7%–45.2%] | 75.8% [69.6%–81.7%] | 98.7% [97.3%–99.8%] | 98.7% [97.1%–99.8%] |
| Detecção do bug humano | 95.7% [93.3%–97.8%] | 93.5% [89.7%–96.9%] | 94.9% [91.7%–97.5%] | 97.5% [95.5%–99.3%] | 98.7% [97.3%–99.8%] | 98.7% [97.1%–99.8%] |
| Mutation score (metade de avaliação) | 95.8% [93.8%–97.7%] | 93.7% [90.0%–96.8%] | 94.6% [91.4%–97.4%] | 97.8% [95.7%–99.5%] | 98.4% [96.9%–99.5%] | 98.5% [96.9%–99.7%] |
| Mutation score (todos os mutantes) | 95.8% [93.7%–97.7%] | 94.1% [90.5%–97.1%] | 94.8% [91.6%–97.5%] | 98.0% [95.9%–99.5%] | 98.4% [97.0%–99.5%] | 98.6% [96.9%–99.7%] |
| Execuções com falso alarme | 18.2% [13.5%–23.4%] | 30.0% [24.2%–36.0%] | 59.5% [53.2%–65.9%] | 22.7% [16.7%–29.1%] | 0.0% [0.0%–0.0%] | 0.0% [0.0%–0.0%] |
| Execuções utilizáveis | 96.9% [95.1%–98.4%] | 99.6% [98.9%–100.0%] | 95.5% [92.6%–98.0%] | 98.7% [96.9%–100.0%] | 98.7% [97.3%–99.8%] | 98.7% [97.1%–99.8%] |
| Nº de testes | 13.4 [12.6–14.2] | 9.8 [9.4–10.3] | 20.8 [20.1–21.4] | 20.7 [20.2–21.1] | 28.2 [27.1–29.5] | 30.3 [28.9–31.8] |

## Diferenças pareadas (por tarefa)

p de Wilcoxon (pares com diferença zero descartados); p Holm ajusta dentro de cada métrica pelas 8 comparações.

| Métrica | Comparação | Diferença [IC 95%] | p | p Holm | tarefas melhor / igual / pior |
|---|---|---|---|---|---|
| Sucesso (pega o bug, 0 falso alarme) | B-A | -10.5 p.p. [-16.1 p.p. a -4.9 p.p.] | 0.00038 | 0.00152 | 21 / 82 / 46 |
| Sucesso (pega o bug, 0 falso alarme) | B2-A | -39.8 p.p. [-46.3 p.p. a -33.3 p.p.] | 5.6e-17 | 4.48e-16 | 5 / 44 / 100 |
| Sucesso (pega o bug, 0 falso alarme) | B3-A | -2.9 p.p. [-8.9 p.p. a +3.1 p.p.] | 0.543 | 1 | 30 / 86 / 33 |
| Sucesso (pega o bug, 0 falso alarme) | RA-A | +19.9 p.p. [+14.8 p.p. a +25.3 p.p.] | 1.91e-10 | 1.12e-09 | 53 / 93 / 3 |
| Sucesso (pega o bug, 0 falso alarme) | RC-A | +19.9 p.p. [+14.8 p.p. a +25.3 p.p.] | 1.87e-10 | 1.12e-09 | 52 / 95 / 2 |
| Sucesso (pega o bug, 0 falso alarme) | B2-B | -29.3 p.p. [-35.6 p.p. a -23.0 p.p.] | 1.1e-12 | 7.71e-12 | 13 / 50 / 86 |
| Sucesso (pega o bug, 0 falso alarme) | B3-B | +7.6 p.p. [+0.4 p.p. a +14.8 p.p.] | 0.0165 | 0.0494 | 50 / 72 / 27 |
| Sucesso (pega o bug, 0 falso alarme) | RC-RA | +0.0 p.p. [-1.3 p.p. a +1.3 p.p.] | 1 | 1 | 4 / 142 / 3 |
| Detecção do bug humano | B-A | -2.2 p.p. [-6.0 p.p. a +1.1 p.p.] | 0.275 | 1 | 11 / 128 / 10 |
| Detecção do bug humano | B2-A | -0.9 p.p. [-4.5 p.p. a +2.5 p.p.] | 0.588 | 1 | 12 / 124 / 13 |
| Detecção do bug humano | B3-A | +1.8 p.p. [-0.9 p.p. a +4.5 p.p.] | 0.284 | 1 | 14 / 129 / 6 |
| Detecção do bug humano | RA-A | +2.9 p.p. [+0.7 p.p. a +5.4 p.p.] | 0.0105 | 0.0839 | 14 / 131 / 4 |
| Detecção do bug humano | RC-A | +2.9 p.p. [+0.7 p.p. a +5.4 p.p.] | 0.0134 | 0.0938 | 13 / 133 / 3 |
| Detecção do bug humano | B2-B | +1.3 p.p. [-2.5 p.p. a +5.4 p.p.] | 0.557 | 1 | 10 / 130 / 9 |
| Detecção do bug humano | B3-B | +4.0 p.p. [+0.0 p.p. a +8.1 p.p.] | 0.0665 | 0.399 | 14 / 129 / 6 |
| Detecção do bug humano | RC-RA | +0.0 p.p. [-1.3 p.p. a +1.3 p.p.] | 1 | 1 | 4 / 142 / 3 |
| Mutation score (metade de avaliação) | B-A | -2.1 p.p. [-6.2 p.p. a +1.6 p.p.] | 0.672 | 1 | 13 / 111 / 18 |
| Mutation score (metade de avaliação) | B2-A | -1.2 p.p. [-4.6 p.p. a +2.0 p.p.] | 0.582 | 1 | 15 / 113 / 14 |
| Mutation score (metade de avaliação) | B3-A | +2.0 p.p. [-0.6 p.p. a +4.6 p.p.] | 0.0951 | 0.475 | 17 / 117 / 8 |
| Mutation score (metade de avaliação) | RA-A | +2.5 p.p. [+0.6 p.p. a +4.6 p.p.] | 0.0104 | 0.0729 | 16 / 120 / 6 |
| Mutation score (metade de avaliação) | RC-A | +2.7 p.p. [+0.6 p.p. a +5.0 p.p.] | 0.00911 | 0.0729 | 16 / 122 / 4 |
| Mutation score (metade de avaliação) | B2-B | +0.9 p.p. [-3.0 p.p. a +4.8 p.p.] | 0.731 | 1 | 16 / 116 / 10 |
| Mutation score (metade de avaliação) | B3-B | +4.1 p.p. [+0.3 p.p. a +8.1 p.p.] | 0.0193 | 0.116 | 21 / 114 / 7 |
| Mutation score (metade de avaliação) | RC-RA | +0.2 p.p. [-1.4 p.p. a +1.6 p.p.] | 0.633 | 1 | 7 / 130 / 5 |
| Mutation score (todos os mutantes) | B-A | -1.7 p.p. [-5.7 p.p. a +1.8 p.p.] | 0.712 | 1 | 15 / 107 / 20 |
| Mutation score (todos os mutantes) | B2-A | -1.0 p.p. [-4.3 p.p. a +2.0 p.p.] | 0.864 | 1 | 18 / 109 / 15 |
| Mutation score (todos os mutantes) | B3-A | +2.2 p.p. [-0.2 p.p. a +4.7 p.p.] | 0.0342 | 0.171 | 20 / 114 / 8 |
| Mutation score (todos os mutantes) | RA-A | +2.5 p.p. [+0.5 p.p. a +4.7 p.p.] | 0.012 | 0.0816 | 19 / 116 / 7 |
| Mutation score (todos os mutantes) | RC-A | +2.8 p.p. [+0.6 p.p. a +5.1 p.p.] | 0.00594 | 0.0475 | 19 / 119 / 4 |
| Mutation score (todos os mutantes) | B2-B | +0.7 p.p. [-3.1 p.p. a +4.6 p.p.] | 0.588 | 1 | 19 / 113 / 10 |
| Mutation score (todos os mutantes) | B3-B | +3.9 p.p. [+0.3 p.p. a +7.9 p.p.] | 0.0117 | 0.0816 | 23 / 112 / 7 |
| Mutation score (todos os mutantes) | RC-RA | +0.2 p.p. [-1.4 p.p. a +1.7 p.p.] | 0.551 | 1 | 8 / 130 / 4 |
| Execuções com falso alarme | B-A | +11.7 p.p. [+6.3 p.p. a +17.3 p.p.] | 0.000117 | 0.000468 | 47 / 85 / 17 |
| Execuções com falso alarme | B2-A | +40.9 p.p. [+34.4 p.p. a +47.4 p.p.] | 1.35e-16 | 1.08e-15 | 97 / 45 / 4 |
| Execuções com falso alarme | B3-A | +4.4 p.p. [-1.4 p.p. a +10.2 p.p.] | 0.0632 | 0.19 | 32 / 90 / 26 |
| Execuções com falso alarme | RA-A | -18.2 p.p. [-23.3 p.p. a -13.4 p.p.] | 1.44e-09 | 8.62e-09 | 0 / 102 / 47 |
| Execuções com falso alarme | RC-A | -18.2 p.p. [-23.4 p.p. a -13.5 p.p.] | 1.44e-09 | 8.62e-09 | 0 / 102 / 47 |
| Execuções com falso alarme | B2-B | +28.9 p.p. [+22.4 p.p. a +35.3 p.p.] | 5.14e-12 | 3.6e-11 | 84 / 49 / 13 |
| Execuções com falso alarme | B3-B | -7.4 p.p. [-14.4 p.p. a -0.5 p.p.] | 0.176 | 0.351 | 27 / 72 / 49 |
| Execuções com falso alarme | RC-RA | +0.0 p.p. [+0.0 p.p. a +0.0 p.p.] | 1 | 1 | 0 / 149 / 0 |
| Execuções utilizáveis | B-A | +2.7 p.p. [+1.1 p.p. a +4.5 p.p.] | 0.0027 | 0.0189 | 12 / 136 / 1 |
| Execuções utilizáveis | B2-A | -1.3 p.p. [-4.3 p.p. a +1.6 p.p.] | 0.373 | 1 | 10 / 128 / 11 |
| Execuções utilizáveis | B3-A | +1.8 p.p. [-0.2 p.p. a +3.8 p.p.] | 0.116 | 0.465 | 12 / 134 / 3 |
| Execuções utilizáveis | RA-A | +1.8 p.p. [+0.0 p.p. a +3.6 p.p.] | 0.0328 | 0.197 | 12 / 133 / 4 |
| Execuções utilizáveis | RC-A | +1.8 p.p. [-0.2 p.p. a +3.8 p.p.] | 0.0393 | 0.197 | 11 / 135 / 3 |
| Execuções utilizáveis | B2-B | -4.0 p.p. [-6.7 p.p. a -1.8 p.p.] | 0.00176 | 0.014 | 0 / 137 / 12 |
| Execuções utilizáveis | B3-B | -0.9 p.p. [-2.9 p.p. a +0.7 p.p.] | 0.336 | 1 | 2 / 144 / 3 |
| Execuções utilizáveis | RC-RA | +0.0 p.p. [-1.6 p.p. a +1.3 p.p.] | 1 | 1 | 4 / 142 / 3 |
| Nº de testes | B-A | -3.5 [-4.2 a -2.8] | 9.53e-19 | 1.91e-18 | 17 / 4 / 128 |
| Nº de testes | B2-A | +7.4 [+6.5 a +8.3] | 1.01e-19 | 3.02e-19 | 135 / 0 / 14 |
| Nº de testes | B3-A | +7.3 [+6.5 a +8.2] | 1.82e-20 | 7.28e-20 | 133 / 0 / 16 |
| Nº de testes | RA-A | +14.9 [+13.9 a +15.9] | 3.35e-26 | 2.68e-25 | 149 / 0 / 0 |
| Nº de testes | RC-A | +16.9 [+15.6 a +18.4] | 6.08e-26 | 3.08e-25 | 147 / 0 / 2 |
| Nº de testes | B2-B | +10.9 [+10.4 a +11.5] | 5.13e-26 | 3.08e-25 | 145 / 0 / 4 |
| Nº de testes | B3-B | +10.9 [+10.4 a +11.3] | 3.84e-26 | 2.69e-25 | 147 / 0 / 2 |
| Nº de testes | RC-RA | +2.1 [+0.9 a +3.2] | 0.00133 | 0.00133 | 82 / 3 / 64 |

## Custo (tokens medidos × US$ 0.10 / 0.50 por 1M de entrada / saída)

| Condição | Execuções | Tokens entrada | Tokens saída | Chamadas/execução | US$ |
|---|---|---|---|---|---|
| A | 447 | 376,068 | 451,030 | 1.00 | 0.263 |
| B | 447 | 654,285 | 528,032 | 1.10 | 0.329 |
| B2 | 447 | 1,235,196 | 1,250,956 | 1.25 | 0.749 |
| B3 | 447 | 1,350,913 | 1,171,300 | 3.36 | 0.721 |
| RA | 447 | 513,357 | 896,190 | 1.00 | 0.499 |
| RC | 447 | 1,243,003 | 1,082,759 | 1.35 | 0.666 |
| **Total** | 2682 | 5,372,822 | 5,380,267 | | 3.227 |

## Rodadas de regressão

- RA: média 0.00 rodadas; distribuição {0: 447}
- RC: média 0.35 rodadas; distribuição {0: 365, 1: 9, 2: 73}
