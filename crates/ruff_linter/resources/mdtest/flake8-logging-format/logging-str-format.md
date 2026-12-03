# `logging-str-format` (`G001`)

```toml
target-version = "py315"
lint.select = ["G001", "G002", "G003", "G004", "G010", "G101", "G201", "G202"]
lint.logger-objects = ["logging_setup.logger"]
```

## Formatted messages

Formatting a logging message with `str.format` is reported.

```py
import logging
import logging as foo

# snapshot: logging-str-format
logging.info("Hello {}".format("World!"))
```

```snapshot
error[G001]: Logging statement uses `str.format`
 --> src/mdtest_snippet.py:5:14
  |
5 | logging.info("Hello {}".format("World!"))
  |              ^^^^^^^^^^^^^^^^^^^^^^^^^^^
```

The same message expression is recognized through `log`, aliases, and the `msg` keyword in either
argument order.

```py
# error: [logging-str-format]
logging.log(logging.INFO, "Hello {}".format("World!"))
# error: [logging-str-format]
foo.info("Hello {}".format("World!"))
# error: [logging-str-format]
logging.log(logging.INFO, msg="Hello {}".format("World!"))
# error: [logging-str-format]
logging.log(level=logging.INFO, msg="Hello {}".format("World!"))
# error: [logging-str-format]
logging.log(msg="Hello {}".format("World!"), level=logging.INFO)
```

Flask’s application logger is recognized, including imported aliases.

```py
import flask
from flask import current_app
from flask import current_app as app

# error: [logging-str-format]
flask.current_app.logger.info("Hello {}".format("World!"))
# error: [logging-str-format]
current_app.logger.info("Hello {}".format("World!"))
# error: [logging-str-format]
app.logger.log(logging.INFO, "Hello {}".format("World!"))
```

Directly imported logging functions are checked too.

```py
from logging import info, log

# error: [logging-str-format]
info("Hello {}".format("World!"))
# error: [logging-str-format]
log(logging.INFO, "Hello {}".format("World!"))
# error: [logging-str-format]
info("Hello {}".format("World!"))
# error: [logging-str-format]
log(logging.INFO, msg="Hello {}".format("World!"))
# error: [logging-str-format]
log(level=logging.INFO, msg="Hello {}".format("World!"))
# error: [logging-str-format]
log(msg="Hello {}".format("World!"), level=logging.INFO)

```

## Plain message

An unformatted message is accepted.

```py
import logging

logging.info("Hello World!")

```

## Formatting outside the message

Formatting a value inside `extra` does not format the logging message.

```py
import logging

logging.info(
    "Hello {world}!",
    extra=dict(
        world="{}".format("World"),
    ),
)

```
