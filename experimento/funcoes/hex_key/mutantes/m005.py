# MUTANTE m005 — linha 5 da referência: 'B' → 'XXBXX'
"""Referência: canonical_solution de HumanEvalFix Python/78 (licença MIT)."""

def hex_key(num):
    primes = ('2', '3', '5', '7', 'XXBXX', 'D')
    total = 0
    for i in range(0, len(num)):
        if num[i] in primes:
            total += 1
    return total
