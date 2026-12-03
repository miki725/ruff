# `verbose-decimal-constructor` (`FURB157`)

```toml
target-version = "py315"
lint.select = ["FURB157"]
```

## Qualified decimal constructor

A decimal constructed from an integer string can instead receive the integer directly. The fix is safe.

```py
import decimal

# snapshot: verbose-decimal-constructor
decimal.Decimal("0")

```

```snapshot
error[FURB157]: Verbose expression in `Decimal` constructor
 --> src/mdtest_snippet.py:4:17
  |
4 | decimal.Decimal("0")
  |                 ^^^
help: Replace with `0`
  |
3 | # snapshot: verbose-decimal-constructor
  - decimal.Decimal("0")
4 + decimal.Decimal(0)
5 |
  |
```

Passing the integer already needs no change.

```py
decimal.Decimal(0)

```
