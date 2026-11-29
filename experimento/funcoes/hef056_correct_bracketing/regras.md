# correct_bracketing

Especificação original do HumanEval (docstring, em inglês).

## Regras

- **R1** — Comportamento descrito na docstring abaixo:

  ```text
  brackets is a string of "<" and ">".
  return True if every opening bracket has a corresponding closing bracket.
  >>> correct_bracketing("<")
  False
  >>> correct_bracketing("<>")
  True
  >>> correct_bracketing("<<><>>")
  True
  >>> correct_bracketing("><<>")
  False
  ```

Código completo da declaração (sem implementação):

```python


def correct_bracketing(brackets: str):
    """ brackets is a string of "<" and ">".
    return True if every opening bracket has a corresponding closing bracket.

    >>> correct_bracketing("<")
    False
    >>> correct_bracketing("<>")
    True
    >>> correct_bracketing("<<><>>")
    True
    >>> correct_bracketing("><<>")
    False
    """
```
