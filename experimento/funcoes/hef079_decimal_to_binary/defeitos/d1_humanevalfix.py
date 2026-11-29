# DEFEITO HUMANO (HumanEvalFix Python/79, bug_type: missing logic)
def decimal_to_binary(decimal):
    return "db" + bin(decimal)[2:] + "d"
