# DEFEITO HUMANO (HumanEvalFix Python/57, bug_type: operator misuse)
def monotonic(l: list):
    if l == sorted(l) or l == sorted(l, reverse=True):
        return False
    return True
