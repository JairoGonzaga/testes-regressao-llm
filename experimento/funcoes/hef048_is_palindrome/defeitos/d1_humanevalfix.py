# DEFEITO HUMANO (HumanEvalFix Python/48, bug_type: value misuse)
def is_palindrome(text: str):
    for i in range(len(text)):
        if text[i] != text[len(text) - i]:
            return False
    return True
