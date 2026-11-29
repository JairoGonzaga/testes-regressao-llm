# pluck

Recebe uma lista de inteiros não negativos (nós de um galho) e "colhe" um nó: o de menor valor par.

## Regras

- **R1** — Retorna `[valor, índice]`, onde `valor` é o menor número PAR de `arr` e `índice` é a sua posição em `arr` (contando de 0). Ex.: `pluck([4, 2, 3])` → `[2, 1]`.
- **R2** — Se o menor valor par aparece mais de uma vez, usa a ocorrência de MENOR índice. Ex.: `pluck([5, 4, 8, 4, 8])` → `[4, 1]`.
- **R3** — Se `arr` está vazia ou não tem nenhum valor par, retorna `[]`.
- **R4** — 0 é par e pode ser o menor valor. Ex.: `pluck([5, 0, 3, 0, 4, 2])` → `[0, 1]`.

## Fora do escopo

- Valores negativos ou não inteiros.
