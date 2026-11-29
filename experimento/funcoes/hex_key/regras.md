# hex_key

Recebe um número hexadecimal como string e conta quantos dos seus dígitos são primos.

## Regras

- **R1** — Conta quantos caracteres de `num` são dígitos hexadecimais cujo valor é primo: `2`, `3`, `5`, `7`, `B` (= 11) e `D` (= 13). Cada ocorrência conta. Ex.: `hex_key("1077E")` → `2`.
- **R2** — Os demais dígitos (`0`, `1`, `4`, `6`, `8`, `9`, `A`, `C`, `E`, `F`) não contam. Ex.: `hex_key("AB")` → `1`.
- **R3** — String vazia → `0`.

## Fora do escopo

- Letras minúsculas ou caracteres que não são dígitos hexadecimais (a entrada é sempre válida).
