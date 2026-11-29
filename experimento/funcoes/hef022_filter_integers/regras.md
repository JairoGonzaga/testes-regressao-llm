# filter_integers

Especificação original do HumanEval (docstring, em inglês).

## Regras

- **R1** — Comportamento descrito na docstring abaixo:

  ```text
  Filter given list of any python values only for integers
  >>> filter_integers(['a', 3.14, 5])
  [5]
  >>> filter_integers([1, 2, 3, 'abc', {}, []])
  [1, 2, 3]
  ```

Código completo da declaração (sem implementação):

```python
from typing import List, Any


def filter_integers(values: List[Any]) -> List[int]:
    """ Filter given list of any python values only for integers
    >>> filter_integers(['a', 3.14, 5])
    [5]
    >>> filter_integers([1, 2, 3, 'abc', {}, []])
    [1, 2, 3]
    """
```
