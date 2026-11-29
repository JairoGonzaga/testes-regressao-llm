# DEFEITO HUMANO (HumanEvalFix Python/77, bug_type: missing logic)
def iscube(a):
    a = abs(a)
    return int(round(a ** (1. / 3))) == a
