# same_chars

Especificação original do HumanEval (docstring, em inglês).

## Regras

- **R1** — Comportamento descrito na docstring abaixo:

  ```text
  Check if two words have the same characters.
  >>> same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc')
  True
  >>> same_chars('abcd', 'dddddddabc')
  True
  >>> same_chars('dddddddabc', 'abcd')
  True
  >>> same_chars('eabcd', 'dddddddabc')
  False
  >>> same_chars('abcd', 'dddddddabce')
  False
  >>> same_chars('eabcdzzzz', 'dddzzzzzzzddddabc')
  False
  ```

Código completo da declaração (sem implementação):

```python


def same_chars(s0: str, s1: str):
    """
    Check if two words have the same characters.
    >>> same_chars('eabcdzzzz', 'dddzzzzzzzddeddabc')
    True
    >>> same_chars('abcd', 'dddddddabc')
    True
    >>> same_chars('dddddddabc', 'abcd')
    True
    >>> same_chars('eabcd', 'dddddddabc')
    False
    >>> same_chars('abcd', 'dddddddabce')
    False
    >>> same_chars('eabcdzzzz', 'dddzzzzzzzddddabc')
    False
    """
```
