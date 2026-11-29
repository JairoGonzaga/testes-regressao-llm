# DEFEITO HUMANO (HumanEvalFix Python/49, bug_type: value misuse)
def modp(n: int, p: int):
    ret = 0
    for i in range(n):
        ret = (2 * ret) % p
    return ret
