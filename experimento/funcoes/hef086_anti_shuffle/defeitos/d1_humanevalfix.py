# DEFEITO HUMANO (HumanEvalFix Python/86, bug_type: missing logic)
def anti_shuffle(s):
    return ''.join([''.join(sorted(list(i))) for i in s.split(' ')])
