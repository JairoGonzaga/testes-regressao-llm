# check_dict_case

Diz se todas as chaves de um dicionário são strings minúsculas ou se todas são strings maiúsculas.

## Regras

- **R1** — Retorna `True` se o dicionário não é vazio e TODAS as chaves são strings em minúsculas (no sentido de `str.islower()`: tem ao menos uma letra e nenhuma maiúscula; ex.: `"a1"` conta). Os valores não importam.
- **R2** — Retorna `True` se o dicionário não é vazio e TODAS as chaves são strings em maiúsculas (no sentido de `str.isupper()`).
- **R3** — Se alguma chave não é string (ex.: `5`), retorna `False`.
- **R4** — Retorna `False` se há chaves minúsculas E maiúsculas misturadas, ou se alguma chave não é nem minúscula nem maiúscula (ex.: `"Name"`, `"123"`). Todas as chaves contam, não só as primeiras.
- **R5** — Dicionário vazio → `False`.

## Fora do escopo

- Chaves com letras não ASCII.
