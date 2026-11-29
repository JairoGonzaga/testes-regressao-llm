# DEFEITO HUMANO (HumanEvalFix Python/83, bug_type: excess logic)
def starts_one_ends(n):
    if n == 1: return 1
    return 18 * n * (10 ** (n - 2))
