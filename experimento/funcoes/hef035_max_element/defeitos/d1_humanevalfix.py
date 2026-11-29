# DEFEITO HUMANO (HumanEvalFix Python/35, bug_type: operator misuse)
def max_element(l: list):
    m = l[0]
    for e in l:
        if e < m:
            m = e
    return m
