# bf

Lista os planetas cujas órbitas ficam entre as órbitas de dois planetas dados.

## Regras

- **R1** — Os planetas, do mais próximo ao mais distante do Sol, são: `"Mercury"`, `"Venus"`, `"Earth"`, `"Mars"`, `"Jupiter"`, `"Saturn"`, `"Uranus"`, `"Neptune"` (exatamente essa grafia, com inicial maiúscula).
- **R2** — Retorna uma TUPLA com os planetas estritamente entre `planet1` e `planet2`, ordenados do mais próximo ao mais distante do Sol, não importa qual dos dois vem primeiro. Ex.: `bf("Jupiter", "Neptune")` → `("Saturn", "Uranus")`; `bf("Earth", "Mercury")` → `("Venus",)`.
- **R3** — Se os dois planetas são vizinhos ou são o mesmo planeta, retorna `()`.
- **R4** — Se `planet1` ou `planet2` não é um dos nomes de R1 (outra grafia, minúsculas, "Pluto"...), retorna `()`.

## Fora do escopo

- Argumentos que não são strings.
