# MUTANTE m003 — linha 6 da referência: 2 → 3
"""Referência: canonical_solution de HumanEvalFix Python/68 (licença MIT)."""

def pluck(arr):
    if len(arr) == 0:
        return []
    evens = list(filter(lambda x: x % 3 == 0, arr))
    if evens == []:
        return []
    return [min(evens), arr.index(min(evens))]
