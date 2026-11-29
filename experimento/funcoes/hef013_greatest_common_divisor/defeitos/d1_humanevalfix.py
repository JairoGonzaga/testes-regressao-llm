# DEFEITO HUMANO (HumanEvalFix Python/13, bug_type: variable misuse)
def greatest_common_divisor(a: int, b: int) -> int:
    while b:
        a, b = b, a % b
    return b
