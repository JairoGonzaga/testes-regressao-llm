# DEFEITO HUMANO (HumanEvalFix Python/162, bug_type: function misuse)
def string_to_md5(text):
    import hashlib
    return hashlib.md5('text').hexdigest() if text else None
