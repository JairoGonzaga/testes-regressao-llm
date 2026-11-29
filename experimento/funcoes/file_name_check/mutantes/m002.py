# MUTANTE m002 — linha 5 da referência: 'exe' → 'XXexeXX'
"""Referência: canonical_solution de HumanEvalFix Python/141 (licença MIT)."""

def file_name_check(file_name):
    suf = ['txt', 'XXexeXX', 'dll']
    lst = file_name.split(sep='.')
    if len(lst) != 2:
        return 'No'
    if not lst[1] in suf:
        return 'No'
    if len(lst[0]) == 0:
        return 'No'
    if not lst[0][0].isalpha():
        return 'No'
    t = len([x for x in lst[0] if x.isdigit()])
    if t > 3:
        return 'No'
    return 'Yes'
