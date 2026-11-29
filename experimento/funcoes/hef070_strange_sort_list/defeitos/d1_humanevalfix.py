# DEFEITO HUMANO (HumanEvalFix Python/70, bug_type: operator misuse)
def strange_sort_list(lst):
    res, switch = [], False
    while lst:
        res.append(min(lst) if switch else max(lst))
        lst.remove(res[-1])
        switch = not switch
    return res
