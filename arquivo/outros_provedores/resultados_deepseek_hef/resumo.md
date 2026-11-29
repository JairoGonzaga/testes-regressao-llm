# Resultados

Modelo: openai/deepseek-chat. Funções: 11. Execuções: 66 (33 A, 33 B). Versão dos prompts: 63328cdf9f.

Cada função conta uma vez: primeiro tira-se a mediana das repetições de cada condição; depois, a diferença B − A por função. As colunas A e B mostram a mediana entre funções (para execuções utilizáveis, a proporção de todas as execuções). A coluna *B>A / = / B<A* conta funções.

## Comparação pareada (mediana entre funções)

| QP | Métrica | A (direta) | B (agente) | Mediana de B − A | B>A / = / B<A | Melhor quando |
|---|---|---|---|---|---|---|
| QP1 | Falsos alarmes | 0% | 0% | +0 p.p. | 2 / 7 / 2 | menor |
| QP2 | **Detecção de defeitos** | 100% | 100% | +0 p.p. | 0 / 10 / 1 | maior |
| QP2 | Mutation score | 100% | 100% | +0 p.p. | 1 / 8 / 2 | maior |
| QP3 | Cobertura de regras (automática) | 100% | 100% | +0 p.p. | 0 / 10 / 1 | maior |
| QP3 | Cobertura de ramos (auxiliar) | 100% | 100% | +0 p.p. | 0 / 9 / 2 | maior |
| QP4 | **Execuções utilizáveis** | 100% | 100% | +0 p.p. | 0 / 11 / 0 | maior |

Em negrito, a métrica principal de cada questão.

## Tamanho, custo e esforço (QP4) — mediana por execução

| Medida | A (direta) | B (agente) | Mediana de B − A |
|---|---|---|---|
| Testes gerados (casos) | 32 | 18 | -14 |
| Testes válidos | 31 | 18 | -14 |
| Chamadas | 1 | 1 | +0,0 |
| Tokens de entrada | 570 | 840 | +270 |
| Tokens de saída | 1.246 | 1.289 | +211 |
| Tempo (s) | 5,0 | 5,5 | +0,8 |

## Por função (mediana das repetições)

### QP1 — Falsos alarmes

| Função | A | B | B − A |
|---|---|---|---|
| bf | 0% | 100% | +100 p.p. |
| check_dict_case | 0% | 0% | +0 p.p. |
| closest_integer | 0% | 0% | +0 p.p. |
| file_name_check | 3% | 0% | -3 p.p. |
| hex_key | 0% | 0% | +0 p.p. |
| is_sorted | 0% | 0% | +0 p.p. |
| numerical_letter_grade | 4% | 0% | -4 p.p. |
| pluck | 0% | 0% | +0 p.p. |
| quantiles | 3% | 12% | +9 p.p. |
| simplify | 0% | 0% | +0 p.p. |
| valid_date | 0% | 0% | +0 p.p. |

### QP2 — Detecção de defeitos

| Função | A | B | B − A |
|---|---|---|---|
| bf | 100% | 0% | -100 p.p. |
| check_dict_case | 100% | 100% | +0 p.p. |
| closest_integer | 100% | 100% | +0 p.p. |
| file_name_check | 100% | 100% | +0 p.p. |
| hex_key | 100% | 100% | +0 p.p. |
| is_sorted | 100% | 100% | +0 p.p. |
| numerical_letter_grade | 100% | 100% | +0 p.p. |
| pluck | 100% | 100% | +0 p.p. |
| quantiles | 100% | 100% | +0 p.p. |
| simplify | 100% | 100% | +0 p.p. |
| valid_date | 100% | 100% | +0 p.p. |

### QP2 — Mutation score

| Função | A | B | B − A |
|---|---|---|---|
| bf | 100% | 0% | -100 p.p. |
| check_dict_case | 100% | 100% | +0 p.p. |
| closest_integer | 92% | 92% | +0 p.p. |
| file_name_check | 100% | 100% | +0 p.p. |
| hex_key | 100% | 100% | +0 p.p. |
| is_sorted | 100% | 100% | +0 p.p. |
| numerical_letter_grade | 100% | 100% | +0 p.p. |
| pluck | 100% | 100% | +0 p.p. |
| quantiles | 95% | 98% | +3 p.p. |
| simplify | 100% | 100% | +0 p.p. |
| valid_date | 100% | 87% | -13 p.p. |

### QP4 — Execuções utilizáveis

| Função | A | B | B − A |
|---|---|---|---|
| bf | 100% | 100% | +0 p.p. |
| check_dict_case | 100% | 100% | +0 p.p. |
| closest_integer | 100% | 100% | +0 p.p. |
| file_name_check | 100% | 100% | +0 p.p. |
| hex_key | 100% | 100% | +0 p.p. |
| is_sorted | 100% | 100% | +0 p.p. |
| numerical_letter_grade | 100% | 100% | +0 p.p. |
| pluck | 100% | 100% | +0 p.p. |
| quantiles | 100% | 100% | +0 p.p. |
| simplify | 100% | 100% | +0 p.p. |
| valid_date | 100% | 100% | +0 p.p. |

## Limitações

- Com 11 funções a leitura é exploratória: não generaliza para outros modelos ou sistemas.
- A revisão não é totalmente cega: o estilo do código (template × livre) pode revelar a condição.
- Execuções não utilizáveis entram com 0 em detecção e cobertura (ver decisão no topo de analisar.py).
