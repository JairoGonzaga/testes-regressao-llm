# DEFEITO HUMANO (HumanEvalFix Python/55, bug_type: excess logic)
def fib(n: int):
    if n == 0:
        return 0
    if n == 1:
        return 1
    if n == 2:
        return 2
    return fib(n - 1) + fib(n - 2)
