# MUTANTE m012 — linha 21 da referência: 'upper' → 'XXupperXX'
"""Referência: canonical_solution de HumanEvalFix Python/95 (licença MIT)."""

def check_dict_case(dict):
    if len(dict.keys()) == 0:
        return False
    else:
        state = 'start'
        for key in dict.keys():
            if isinstance(key, str) == False:
                state = 'mixed'
                break
            if state == 'start':
                if key.isupper():
                    state = 'upper'
                elif key.islower():
                    state = 'lower'
                else:
                    break
            elif state == 'XXupperXX' and (not key.isupper()) or (state == 'lower' and (not key.islower())):
                state = 'mixed'
                break
            else:
                continue
        return state == 'upper' or state == 'lower'
