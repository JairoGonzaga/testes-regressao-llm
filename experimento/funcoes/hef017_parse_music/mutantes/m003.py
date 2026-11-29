# MUTANTE m003 — linha 18 da referência: '.|' → 'XX.|XX'
"""Referência: canonical_solution de HumanEvalFix Python/17 (licença MIT)."""
from typing import List

def parse_music(music_string: str) -> List[int]:
    """ Input to this function is a string representing musical notes in a special ASCII format.
    Your task is to parse this string and return list of integers corresponding to how many beats does each
    not last.

    Here is a legend:
    'o' - whole note, lasts four beats
    'o|' - half note, lasts two beats
    '.|' - quater note, lasts one beat

    >>> parse_music('o o| .| o| o| .| .| .| .| o o')
    [4, 2, 1, 2, 2, 1, 1, 1, 1, 4, 4]
    """
    note_map = {'o': 4, 'o|': 2, 'XX.|XX': 1}
    return [note_map[x] for x in music_string.split(' ') if x]
