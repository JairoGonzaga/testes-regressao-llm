# DEFEITO HUMANO (HumanEvalFix Python/30, bug_type: operator misuse)
def get_positive(l: list):
    return [e for e in l if e < 0]
