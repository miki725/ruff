# `redundant-exception-in-logging-message` (`TRY401`)

```toml
target-version = "py315"
lint.select = ["TRY401"]
```

## Logged exception objects

A call to `logger.exception` already includes the caught exception, so interpolating the exception object in its message is redundant.

```py
def main_function():
    try:
        process()
        handle()
        finish()
    except Exception as ex:
        # snapshot: redundant-exception-in-logging-message
        logger.exception(f"Found an error: {ex}")
```

```snapshot
error[TRY401]: Redundant exception object included in `logging.exception` call
 --> src/mdtest_snippet.py:8:45
  |
8 |         logger.exception(f"Found an error: {ex}")
  |                                             ^^
```

Nested handlers and repeated references are checked individually; other names are not reported.

```py
def main_function():
    try:
        process()
        handle()
        finish()
    except ValueError as bad:
        if True is False:
            for i in range(10):
                # error: [redundant-exception-in-logging-message]
                logger.exception(f"Found an error: {bad} {good}")
    except IndexError as bad:
        # snapshot: redundant-exception-in-logging-message
        # snapshot: redundant-exception-in-logging-message
        logger.exception(f"Found an error: {bad} {bad}")
    except Exception as bad:
        # error: [redundant-exception-in-logging-message]
        logger.exception(f"Found an error: {bad}")
        # error: [redundant-exception-in-logging-message]
        logger.exception(f"Found an error: {bad}")

        if True:
            # error: [redundant-exception-in-logging-message]
            logger.exception(f"Found an error: {bad}")
```

```snapshot
error[TRY401]: Redundant exception object included in `logging.exception` call
  --> src/mdtest_snippet.py:22:45
   |
22 |         logger.exception(f"Found an error: {bad} {bad}")
   |                                             ^^^


error[TRY401]: Redundant exception object included in `logging.exception` call
  --> src/mdtest_snippet.py:22:51
   |
22 |         logger.exception(f"Found an error: {bad} {bad}")
   |                                                   ^^^
```

The caught object is also redundant in concatenated strings and as a separate logging argument.

```py
import logging

logger = logging.getLogger(__name__)

def func_fstr():
    try:
        ...
    except Exception as ex:
        # error: [redundant-exception-in-logging-message]
        logger.exception(f"Logging an error: {ex}")

def func_concat():
    try:
        ...
    except Exception as ex:
        # snapshot: redundant-exception-in-logging-message
        logger.exception("Logging an error: " + str(ex))

def func_comma():
    try:
        ...
    except Exception as ex:
        # snapshot: redundant-exception-in-logging-message
        logger.exception("Logging an error:", ex)
```

```snapshot
error[TRY401]: Redundant exception object included in `logging.exception` call
  --> src/mdtest_snippet.py:48:53
   |
48 |         logger.exception("Logging an error: " + str(ex))
   |                                                     ^^


error[TRY401]: Redundant exception object included in `logging.exception` call
  --> src/mdtest_snippet.py:55:47
   |
55 |         logger.exception("Logging an error:", ex)
   |                                               ^^
```

A different object or an attribute of the exception does not directly repeat the caught object.

```py
def main_function():
    try:
        process()
        handle()
        finish()
    except Exception as ex:
        logger.exception(f"Found an error: {er}")
        logger.exception(f"Found an error: {ex.field}")
```

The same check applies when `logging.exception` is imported directly.

```py
from logging import error, exception

def main_function():
    try:
        process()
        handle()
        finish()
    except Exception as ex:
        # snapshot: redundant-exception-in-logging-message
        exception(f"Found an error: {ex}")

def main_function():
    try:
        process()
        handle()
        finish()
    except ValueError as bad:
        if True is False:
            for i in range(10):
                # error: [redundant-exception-in-logging-message]
                exception(f"Found an error: {bad} {good}")
    except IndexError as bad:
        # error: [redundant-exception-in-logging-message]
        # error: [redundant-exception-in-logging-message]
        exception(f"Found an error: {bad} {bad}")
    except Exception as bad:
        # error: [redundant-exception-in-logging-message]
        exception(f"Found an error: {bad}")
        # error: [redundant-exception-in-logging-message]
        exception(f"Found an error: {bad}")

        if True:
            # error: [redundant-exception-in-logging-message]
            exception(f"Found an error: {bad}")
```

```snapshot
error[TRY401]: Redundant exception object included in `logging.exception` call
  --> src/mdtest_snippet.py:73:38
   |
73 |         exception(f"Found an error: {ex}")
   |                                      ^^
```

The imported form recognizes f-strings, concatenation, and separate arguments too.

```py
def func_fstr():
    try:
        ...
    except Exception as ex:
        # error: [redundant-exception-in-logging-message]
        exception(f"Logging an error: {ex}")

def func_concat():
    try:
        ...
    except Exception as ex:
        # snapshot: redundant-exception-in-logging-message
        exception("Logging an error: " + str(ex))

def func_comma():
    try:
        ...
    except Exception as ex:
        # snapshot: redundant-exception-in-logging-message
        exception("Logging an error:", ex)
```

```snapshot
error[TRY401]: Redundant exception object included in `logging.exception` call
   --> src/mdtest_snippet.py:110:46
    |
110 |         exception("Logging an error: " + str(ex))
    |                                              ^^


error[TRY401]: Redundant exception object included in `logging.exception` call
   --> src/mdtest_snippet.py:117:40
    |
117 |         exception("Logging an error:", ex)
    |                                        ^^
```

Other names and exception attributes remain accepted with the imported form.

```py
def main_function():
    try:
        process()
        handle()
        finish()
    except Exception as ex:
        exception(f"Found an error: {er}")
        exception(f"Found an error: {ex.field}")
```

Nested handlers preserve the distinction between a shadowed exception binding and the outer captured exception.

```py
def nested():
    try:
        process()
        handle()
    except Exception as ex:
        try:
            finish()
        except Exception as ex:
            # snapshot: redundant-exception-in-logging-message
            logger.exception(f"Found an error: {ex}")

def nested():
    try:
        process()
        handle()
    except Exception as ex:
        try:
            finish()
        except Exception:
            # snapshot: redundant-exception-in-logging-message
            logger.exception(f"Found an error: {ex}")

```

```snapshot
error[TRY401]: Redundant exception object included in `logging.exception` call
   --> src/mdtest_snippet.py:135:49
    |
135 |             logger.exception(f"Found an error: {ex}")
    |                                                 ^^


error[TRY401]: Redundant exception object included in `logging.exception` call
   --> src/mdtest_snippet.py:146:49
    |
146 |             logger.exception(f"Found an error: {ex}")
    |                                                 ^^
```
