# MUTANTE m001 — linha 5 da referência: 0 → 1
"""Referência: canonical_solution de HumanEvalFix Python/68 (licença MIT)."""

def pluck(arr):
    if len(arr) == 1:
        return []
    evens = list(filter(lambda x: x % 2 == 0, arr))
    if evens == []:
        return []
    return [min(evens), arr.index(min(evens))]
