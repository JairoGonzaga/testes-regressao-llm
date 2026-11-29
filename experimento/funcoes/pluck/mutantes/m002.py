# MUTANTE m002 — linha 5 da referência: == → !=
"""Referência: canonical_solution de HumanEvalFix Python/68 (licença MIT)."""

def pluck(arr):
    if len(arr) != 0:
        return []
    evens = list(filter(lambda x: x % 2 == 0, arr))
    if evens == []:
        return []
    return [min(evens), arr.index(min(evens))]
