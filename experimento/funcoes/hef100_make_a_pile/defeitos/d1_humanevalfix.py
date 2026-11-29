# DEFEITO HUMANO (HumanEvalFix Python/100, bug_type: excess logic)
def make_a_pile(n):
    return [n + 2*i + i for i in range(n)]
