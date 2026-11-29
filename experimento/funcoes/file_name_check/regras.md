# file_name_check

Diz se um nome de arquivo é válido, devolvendo `'Yes'` ou `'No'`.

## Regras

- **R1** — Retorna a string `'Yes'` se o nome é válido (todas as regras R2–R5 valem) e `'No'` caso contrário. Ex.: `file_name_check("example.txt")` → `'Yes'`.
- **R2** — O nome deve conter exatamente UM ponto `.`.
- **R3** — A parte antes do ponto não pode ser vazia e deve começar com uma letra latina (`a`–`z` ou `A`–`Z`). Ex.: `"1example.dll"` → `'No'`.
- **R4** — A parte depois do ponto deve ser exatamente `txt`, `exe` ou `dll` (em minúsculas).
- **R5** — O nome não pode ter mais de TRÊS dígitos (`0`–`9`) no total; exatamente três é permitido.

## Fora do escopo

- Letras acentuadas ou caracteres não ASCII.
