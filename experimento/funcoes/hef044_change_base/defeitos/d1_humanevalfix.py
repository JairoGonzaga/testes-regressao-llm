# DEFEITO HUMANO (HumanEvalFix Python/44, bug_type: operator misuse)
def change_base(x: int, base: int):
    ret = ""
    while x > 0:
        ret = str(x % base) + ret
        x -= base
    return ret
