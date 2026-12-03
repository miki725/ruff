# `unnecessary-double-cast-or-process` (`C414`)

```toml
target-version = "py315"
lint.select = ["C414"]
```

## Nested empty collection calls

An unnecessary inner collection or processing call can be removed. The unsafe edits preserve the
outer operation.

```py
# snapshot: unnecessary-double-cast-or-process
set(set())
# snapshot: unnecessary-double-cast-or-process
set(list())
# snapshot: unnecessary-double-cast-or-process
set(tuple())
# snapshot: unnecessary-double-cast-or-process
sorted(reversed())

```

```snapshot
error[C414]: Unnecessary `set()` call within `set()`
 --> src/mdtest_snippet.py:2:1
  |
2 | set(set())
  | ^^^^^^^^^^
help: Remove the inner `set()` call
  |
1 | # snapshot: unnecessary-double-cast-or-process
  - set(set())
2 + set()
3 | # snapshot: unnecessary-double-cast-or-process
  |
note: This is an unsafe fix and may change runtime behavior


error[C414]: Unnecessary `list()` call within `set()`
 --> src/mdtest_snippet.py:4:1
  |
4 | set(list())
  | ^^^^^^^^^^^
help: Remove the inner `list()` call
  |
3 | # snapshot: unnecessary-double-cast-or-process
  - set(list())
4 + set()
5 | # snapshot: unnecessary-double-cast-or-process
  |
note: This is an unsafe fix and may change runtime behavior


error[C414]: Unnecessary `tuple()` call within `set()`
 --> src/mdtest_snippet.py:6:1
  |
6 | set(tuple())
  | ^^^^^^^^^^^^
help: Remove the inner `tuple()` call
  |
5 | # snapshot: unnecessary-double-cast-or-process
  - set(tuple())
6 + set()
7 | # snapshot: unnecessary-double-cast-or-process
  |
note: This is an unsafe fix and may change runtime behavior


error[C414]: Unnecessary `reversed()` call within `sorted()`
 --> src/mdtest_snippet.py:8:1
  |
8 | sorted(reversed())
  | ^^^^^^^^^^^^^^^^^^
help: Remove the inner `reversed()` call
  |
7 | # snapshot: unnecessary-double-cast-or-process
  - sorted(reversed())
8 + sorted()
  |
note: This is an unsafe fix and may change runtime behavior
```
