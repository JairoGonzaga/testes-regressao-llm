# DEFEITO HUMANO (HumanEvalFix Python/67, bug_type: value misuse)
def fruit_distribution(s,n):
    lis = list()
    for i in s.split(' '):
        if i.isdigit():
            lis.append(int(i))
    return n - sum(lis) - 1
