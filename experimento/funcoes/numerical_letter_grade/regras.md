# numerical_letter_grade

Converte uma lista de GPAs (notas de 0.0 a 4.0) em conceitos por letra.

## Regras

- **R1** — Retorna uma lista com um conceito (string) para cada GPA de `grades`, na mesma ordem. Lista vazia → `[]`.
- **R2** — GPA igual a 4.0 → `"A+"`.
- **R3** — Faixas, verificadas de cima para baixo (o limite é EXCLUSIVO): `> 3.7` → `"A"`; `> 3.3` → `"A-"`; `> 3.0` → `"B+"`; `> 2.7` → `"B"`; `> 2.3` → `"B-"`; `> 2.0` → `"C+"`; `> 1.7` → `"C"`; `> 1.3` → `"C-"`; `> 1.0` → `"D+"`; `> 0.7` → `"D"`; `> 0.0` → `"D-"`. Um valor exatamente no limite cai na faixa de baixo (ex.: 3.7 → `"A-"`, 1.0 → `"D"`).
- **R4** — GPA igual a 0.0 → `"E"`.

## Fora do escopo

- GPA negativo ou maior que 4.0.
