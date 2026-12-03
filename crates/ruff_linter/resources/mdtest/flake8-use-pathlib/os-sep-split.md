# `os-sep-split` (`PTH206`)

```toml
target-version = "py315"
lint.select = ["PTH206"]
```

## Splitting on a path separator

Splitting a string on `os.sep` is reported. `Path.parts` provides path components.

```py
import os

from os import sep

file_name = "foo/bar"

# snapshot: os-sep-split
"foo/bar/".split(os.sep)
```

```snapshot
error[PTH206]: Replace `.split(os.sep)` with `Path.parts`
 --> src/mdtest_snippet.py:8:12
  |
8 | "foo/bar/".split(os.sep)
  |            ^^^^^
```

Keyword arguments, indexing and slicing do not change the check.

```py
# error: [os-sep-split]
"foo/bar/".split(sep=os.sep)

# error: [os-sep-split]
"foo/bar/".split(os.sep)[-1]

# error: [os-sep-split]
"foo/bar/".split(os.sep)[-2]

# error: [os-sep-split]
"foo/bar/".split(os.sep)[-2:]
```

An imported separator and more complex path expressions are recognized too.

```py
# error: [os-sep-split]
"fizz/buzz".split(sep)

# error: [os-sep-split]
"fizz/buzz".split(sep)[-1]

# error: [os-sep-split]
os.path.splitext("path/to/hello_world.py")[0].split(os.sep)[-1]

# error: [os-sep-split]
file_name.split(os.sep)

# error: [os-sep-split]
(os.path.abspath(file_name)).split(os.sep)
```

Other separators and calls specifying a maximum number of splits are accepted.

```py
"foo/bar/".split("/")

"foo/bar/".split(os.sep, 1)

"foo/bar/".split(1, sep=os.sep)

```
