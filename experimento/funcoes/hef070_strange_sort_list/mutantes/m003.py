# MUTANTE m003 — linha 18 da referência: remove not
"""Referência: canonical_solution de HumanEvalFix Python/70 (licença MIT)."""

def strange_sort_list(lst):
    """
    Given list of integers, return list in strange order.
    Strange sorting, is when you start with the minimum value,
    then maximum of the remaining integers, then minimum and so on.

    Examples:
    strange_sort_list([1, 2, 3, 4]) == [1, 4, 2, 3]
    strange_sort_list([5, 5, 5, 5]) == [5, 5, 5, 5]
    strange_sort_list([]) == []
    """
    res, switch = ([], True)
    while lst:
        res.append(min(lst) if switch else max(lst))
        lst.remove(res[-1])
        switch = switch
    return res
