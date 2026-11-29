# is_sorted

Diz se uma lista de inteiros não negativos está em ordem crescente, sem números repetidos demais.

## Regras

- **R1** — Retorna `True` se a lista está em ordem crescente (cada elemento é maior OU IGUAL ao anterior) e `False` caso contrário. Ex.: `is_sorted([1, 3, 2, 4, 5])` → `False`.
- **R2** — Se algum número aparece 3 ou mais vezes, retorna `False`, mesmo que a lista esteja ordenada. Aparecer 2 vezes é permitido: `is_sorted([1, 2, 2, 3, 3, 4])` → `True`, `is_sorted([1, 2, 2, 2, 3, 4])` → `False`.
- **R3** — Lista vazia ou com um único elemento → `True`.

## Fora do escopo

- Números negativos ou não inteiros.
