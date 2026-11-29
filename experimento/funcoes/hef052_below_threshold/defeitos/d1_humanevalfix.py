# DEFEITO HUMANO (HumanEvalFix Python/52, bug_type: operator misuse)
def below_threshold(l: list, t: int):
    for e in l:
        if e >= t:
            return True
    return False
