# DEFEITO HUMANO (HumanEvalFix Python/15, bug_type: value misuse)
def string_sequence(n: int) -> str:
    return ' '.join([str(x) for x in range(n)])
