# valid_date

Valida uma data escrita como string no formato mês-dia-ano (`mm-dd-yyyy`).

## Regras

- **R1** — A string deve ter exatamente três partes separadas por `-`, na ordem MÊS-DIA-ANO, e cada parte deve ser um número inteiro. Caso contrário retorna `False` (ex.: `""`, `"06/04/2020"`, `"04122003"`, `"2003-04"` → `False`).
- **R2** — O mês deve estar entre 1 e 12; fora disso, `False` (ex.: `"15-01-2012"` → `False`).
- **R3** — Para os meses 1, 3, 5, 7, 8, 10 e 12 o dia deve estar entre 1 e 31.
- **R4** — Para os meses 4, 6, 9 e 11 o dia deve estar entre 1 e 30.
- **R5** — Para o mês 2 o dia deve estar entre 1 e 29, qualquer que seja o ano (`"02-29-2001"` → `True`).
- **R6** — Se todas as condições acima valem, retorna `True` (ex.: `"03-11-2000"` → `True`).

## Fora do escopo

- Espaços ou sinais (+/-) dentro das partes; partes com largura diferente de 2-2-4 (ex.: `"4-5-2020"`).
