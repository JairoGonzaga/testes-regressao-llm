# DEFEITO HUMANO (HumanEvalFix Python/31, bug_type: value misuse)
def is_prime(n):
    if n < 1:
        return False
    for k in range(1, n - 1):
        if n % k == 0:
            return False
    return True
