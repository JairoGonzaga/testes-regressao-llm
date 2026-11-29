# DEFEITO HUMANO (HumanEvalFix Python/85, bug_type: value misuse)
def add(lst):
    return sum([lst[i] for i in range(1, len(lst), 1) if lst[i]%2 == 0])
