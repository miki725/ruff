# `expr-and-false` (`SIM223`)

```toml
target-version = "py315"
lint.select = ["SIM223"]
```

## Boolean literal operands

In a condition, an `and` expression ending in `False` can be replaced with `False`, including a nested expression. The fix is unsafe.

<!-- fmt:off -->

```py
if a and False:  # snapshot: expr-and-false
    pass

if (a or b) and False:  # snapshot: expr-and-false
    pass

if a or (b and False):  # snapshot: expr-and-false
    pass

```

```snapshot
error[SIM223]: Use `False` instead of `... and False`
 --> src/mdtest_snippet.py:1:4
  |
1 | if a and False:  # snapshot: expr-and-false
  |    ^^^^^^^^^^^
help: Replace with `False`
  |
  - if a and False:  # snapshot: expr-and-false
1 + if False:  # snapshot: expr-and-false
2 |     pass
  |
note: This is an unsafe fix and may change runtime behavior


error[SIM223]: Use `False` instead of `... and False`
 --> src/mdtest_snippet.py:4:4
  |
4 | if (a or b) and False:  # snapshot: expr-and-false
  |    ^^^^^^^^^^^^^^^^^^
help: Replace with `False`
  |
3 |
  - if (a or b) and False:  # snapshot: expr-and-false
4 + if False:  # snapshot: expr-and-false
5 |     pass
  |
note: This is an unsafe fix and may change runtime behavior


error[SIM223]: Use `False` instead of `... and False`
 --> src/mdtest_snippet.py:7:10
  |
7 | if a or (b and False):  # snapshot: expr-and-false
  |          ^^^^^^^^^^^
help: Replace with `False`
  |
6 |
  - if a or (b and False):  # snapshot: expr-and-false
7 + if a or (False):  # snapshot: expr-and-false
8 |     pass
  |
note: This is an unsafe fix and may change runtime behavior
```

<!-- fmt:on -->

An `or` expression and an existing literal `False` are not reported.

<!-- fmt:off -->

```py
if a or False:
    pass

if False:
    pass

```

<!-- fmt:on -->
