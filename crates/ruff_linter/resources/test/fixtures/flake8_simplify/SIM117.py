while True:
    # SIM117
    with A() as a:
        with B() as b:
            """this
is valid"""

            """the indentation on
            this line is significant"""

            "this is" \
"allowed too"

            ("so is"
"this for some reason")

# SIM117 — two pairs: outer sync pair and inner async pair each combine.
async def f():
    with A():
        with B():
            async with C():
                async with D():
                    pass
