# closest_integer

Recebe um número escrito como string e devolve o inteiro mais próximo dele.

## Regras

- **R1** — `value` é uma string com um número decimal (ex.: `"10"`, `"15.3"`, `"-2.75"`). Retorna o inteiro mais próximo desse número. Ex.: `closest_integer("15.3")` → `15`.
- **R2** — Se o número está exatamente no meio entre dois inteiros, arredonda para LONGE DO ZERO: `"14.5"` → `15`, `"-14.5"` → `-15`, `"2.5"` → `3`. Zeros à direita não mudam isso (`"2.50"` → `3`).
- **R3** — O retorno é sempre `int` (ex.: `"10"` → `10`, `"3.0"` → `3`).

## Fora do escopo

- Notação científica, string vazia, espaços, `inf`/`nan`, mais de 6 casas decimais.
