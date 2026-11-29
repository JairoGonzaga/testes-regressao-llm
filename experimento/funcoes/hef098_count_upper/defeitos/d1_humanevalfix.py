# DEFEITO HUMANO (HumanEvalFix Python/98, bug_type: value misuse)
def count_upper(s):
    count = 0
    for i in range(0,len(s),2):
        if s[i] in "AEIOU":
            count += 2
    return count
