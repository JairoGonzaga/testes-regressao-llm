# DEFEITO HUMANO (HumanEvalFix Python/102, bug_type: variable misuse)
def choose_num(x, y):
    if x > y:
        return -1
    if y % 2 == 0:
        return y
    if x == y:
        return -1
    return x - 1
