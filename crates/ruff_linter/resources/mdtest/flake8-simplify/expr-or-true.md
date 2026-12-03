# `expr-or-true` (`SIM222`)

```toml
target-version = "py315"
lint.select = ["SIM222"]
```

## Boolean literal operands

In a condition, an `or` expression ending in `True` can be replaced with `True`, including a nested expression. The fix is unsafe.

<!-- fmt:off -->

```py
if a or True:  # snapshot: expr-or-true
    pass

if (a or b) or True:  # snapshot: expr-or-true
    pass

if a or (b or True):  # snapshot: expr-or-true
    pass

```

```snapshot
error[SIM222]: Use `True` instead of `... or True`
 --> src/mdtest_snippet.py:1:4
  |
1 | if a or True:  # snapshot: expr-or-true
  |    ^^^^^^^^^
help: Replace with `True`
  |
  - if a or True:  # snapshot: expr-or-true
1 + if True:  # snapshot: expr-or-true
2 |     pass
  |
note: This is an unsafe fix and may change runtime behavior


error[SIM222]: Use `True` instead of `... or True`
 --> src/mdtest_snippet.py:4:4
  |
4 | if (a or b) or True:  # snapshot: expr-or-true
  |    ^^^^^^^^^^^^^^^^
help: Replace with `True`
  |
3 |
  - if (a or b) or True:  # snapshot: expr-or-true
4 + if True:  # snapshot: expr-or-true
5 |     pass
  |
note: This is an unsafe fix and may change runtime behavior


error[SIM222]: Use `True` instead of `... or True`
 --> src/mdtest_snippet.py:7:10
  |
7 | if a or (b or True):  # snapshot: expr-or-true
  |          ^^^^^^^^^
help: Replace with `True`
  |
6 |
  - if a or (b or True):  # snapshot: expr-or-true
7 + if a or (True):  # snapshot: expr-or-true
8 |     pass
  |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

An `and` expression and an existing literal `True` are not reported.

<!-- fmt:off -->

```py
if a and True:  # OK
    pass

if True:  # OK
    pass

```

<!-- fmt:on -->
