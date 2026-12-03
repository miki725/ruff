# `unnecessary-from-float` (`FURB164`)

```toml
target-version = "py315"
lint.select = ["FURB164"]
```

## Qualified numeric constructors

`Fraction.from_float` can be replaced by direct construction when the argument is a float. This replacement is safe.

```py
import decimal
import fractions

# snapshot: unnecessary-from-float
_ = fractions.Fraction.from_float(4.2)

```

```snapshot
error[FURB164]: Verbose method `from_float` in `Fraction` construction
 --> src/mdtest_snippet.py:5:5
  |
5 | _ = fractions.Fraction.from_float(4.2)
  |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Fraction` constructor
  |
4 | # snapshot: unnecessary-from-float
  - _ = fractions.Fraction.from_float(4.2)
5 + _ = fractions.Fraction(4.2)
6 |
  |
```

The qualified `Decimal` method is also redundant, but its replacement is unsafe because constructing from a float can trigger the decimal context’s `FloatOperation` trap.

```py
# snapshot: unnecessary-from-float
_ = decimal.Decimal.from_float(4.2)

```

```snapshot
error[FURB164]: Verbose method `from_float` in `Decimal` construction
 --> src/mdtest_snippet.py:8:5
  |
8 | _ = decimal.Decimal.from_float(4.2)
  |     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
help: Replace with `Decimal` constructor
  |
7 | # snapshot: unnecessary-from-float
  - _ = decimal.Decimal.from_float(4.2)
8 + _ = decimal.Decimal(4.2)
9 |
  |
note: This is an unsafe fix and may change runtime behavior
```

The direct constructor calls are already in the preferred form.

```py
_ = fractions.Fraction(4.2)
_ = decimal.Decimal(4.2)

```
