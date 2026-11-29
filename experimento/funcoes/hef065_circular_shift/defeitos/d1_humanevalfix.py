# DEFEITO HUMANO (HumanEvalFix Python/65, bug_type: variable misuse)
def circular_shift(x, shift):
    s = str(x)
    if shift > len(s):
        return s[::-1]
    else:
        return s[:len(s) - shift] + s[len(s) - shift:]
