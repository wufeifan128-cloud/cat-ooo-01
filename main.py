"""Cat out-of-office entry.

The auto-reply a cat leaves while its human is on vacation.
Recipe: borrow the stiff corporate out-of-office frame, then
let feline priorities take over completely. First the email
gets physically knocked off the desk, like any object a cat
disapproves of. Then the rest is ignored from the warm spot
on the router, because comfort outranks correspondence.
The closing 'effective immediately' keeps the office voice
while the content stays purely cat: dismissive, territorial,
and already asleep somewhere warm and smug.
"""

import os

LINE = (
    "Out of office until my human returns: I have knocked your "
    "email off the desk, and I will ignore the rest from the "
    "warm spot on the router, effective immediately."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
