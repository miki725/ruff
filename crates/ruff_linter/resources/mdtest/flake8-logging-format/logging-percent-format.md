# `logging-percent-format` (`G002`)

```toml
target-version = "py315"
lint.select = ["G001", "G002", "G003", "G004", "G010", "G101", "G201", "G202"]
lint.logger-objects = ["logging_setup.logger"]
```

## Percent-formatted messages

Percent-formatting a logging message eagerly is reported.

```py
import logging

# snapshot: logging-percent-format
logging.info("Hello %s" % "World!")
```

```snapshot
error[G002]: Logging statement uses `%`
 --> src/mdtest_snippet.py:4:14
  |
4 | logging.info("Hello %s" % "World!")
  |              ^^^^^^^^^^^^^^^^^^^^^
```

The same check applies to `log` and directly imported logging functions.

```py
# error: [logging-percent-format]
logging.log(logging.INFO, "Hello %s" % "World!")

from logging import info, log

# error: [logging-percent-format]
info("Hello %s" % "World!")
# error: [logging-percent-format]
log(logging.INFO, "Hello %s" % "World!")

```
