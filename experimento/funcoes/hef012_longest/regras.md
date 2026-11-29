# longest

Especificação original do HumanEval (docstring, em inglês).

## Regras

- **R1** — Comportamento descrito na docstring abaixo:

  ```text
  Out of list of strings, return the longest one. Return the first one in case of multiple
  strings of the same length. Return None in case the input list is empty.
  >>> longest([])
  >>> longest(['a', 'b', 'c'])
  'a'
  >>> longest(['a', 'bb', 'ccc'])
  'ccc'
  ```

Código completo da declaração (sem implementação):

```python
from typing import List, Optional


def longest(strings: List[str]) -> Optional[str]:
    """ Out of list of strings, return the longest one. Return the first one in case of multiple
    strings of the same length. Return None in case the input list is empty.
    >>> longest([])

    >>> longest(['a', 'b', 'c'])
    'a'
    >>> longest(['a', 'bb', 'ccc'])
    'ccc'
    """
```
