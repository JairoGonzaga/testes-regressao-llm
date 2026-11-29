# DEFEITO HUMANO (HumanEvalFix Python/112, bug_type: operator misuse)
def reverse_delete(s,c):
    s = ''.join([char for char in s if char not in c])
    return (s,s[::-1] != s)
