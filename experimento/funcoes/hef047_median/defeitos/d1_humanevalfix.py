# DEFEITO HUMANO (HumanEvalFix Python/47, bug_type: value misuse)
def median(l: list):
    l = sorted(l)
    if len(l) % 2 == 1:
        return l[len(l) // 2]
    else:
        return (l[len(l) - 1 // 2] + l[len(l) // 2]) / 2.0
