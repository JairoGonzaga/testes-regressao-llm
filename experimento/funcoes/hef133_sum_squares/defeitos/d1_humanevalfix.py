# DEFEITO HUMANO (HumanEvalFix Python/133, bug_type: operator misuse)
def sum_squares(lst):
    import math
    squared = 0
    for i in lst:
        squared += math.ceil(i)*2
    return squared
