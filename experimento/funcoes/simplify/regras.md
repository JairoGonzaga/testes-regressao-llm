# simplify

Diz se o produto de duas frações escritas como string é um número inteiro.

## Regras

- **R1** — `x` e `n` são frações no formato `"<numerador>/<denominador>"`, com numerador e denominador inteiros positivos. Retorna `True` se o produto `x · n` é um número inteiro e `False` caso contrário. Ex.: `simplify("1/5", "5/1")` → `True`; `simplify("1/6", "2/1")` → `False`.
- **R2** — As frações não precisam estar simplificadas: `"2/4"` vale o mesmo que `"1/2"` (`simplify("2/4", "4/2")` → `True`).

## Fora do escopo

- Denominador zero, números negativos, frações mal formatadas, números com mais de 6 dígitos.
