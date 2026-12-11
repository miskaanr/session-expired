# Your Session Has Expired: The One-Line Version That Hurts

[![make.fun · u-azazex-your-session-has-expired-the-one-line-6bbcc24e](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![rank](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/miskaanr/session-expired/rank.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)
[![reward](https://make.fun/badge/u-azazex-your-session-has-expired-the-one-line-6bbcc24e/miskaanr/session-expired/reward.svg)](https://make.fun/bounty/u-azazex-your-session-has-expired-the-one-line-6bbcc24e?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-session-has-expired-the-one-line-6bbcc24e)

> Your session has expired — please log in again and retype the three hours of work you just lost.

## Run

Run with the Python standard library (defaults output directory to `out` when `MAKEFUN_OUTPUT_DIR` is unset):

```bash
python3 main.py
```

Or specify a custom output directory:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/session-expired-test python3 main.py
```

`main.py` validates that the line is non-empty, a single line, and 1–199 characters, writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt` with no trailing newline and permissions `0644`, and prints the line and its character count to stdout.

## Verification

Verify the generated output file is byte-identical to the line, has no trailing newline, and has mode `0644`:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/session-expired-test python3 main.py
stat -c '%a %s' /tmp/session-expired-test/entry.txt
```

Expected output:

```text
Your session has expired — please log in again and retype the three hours of work you just lost.
Character count: 96
```

`stat` should report mode `644` and size `98` bytes (96 characters, the em dash is 3 UTF-8 bytes). The file must have no trailing newline.

### Reproducibility

Run the same commands twice into two different directories and compare — the outputs are byte-identical:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/session-expired-a python3 main.py
MAKEFUN_OUTPUT_DIR=/tmp/session-expired-b python3 main.py
cmp /tmp/session-expired-a/entry.txt /tmp/session-expired-b/entry.txt && echo "identical"
python3 -c '
from pathlib import Path
text = Path("/tmp/session-expired-test/entry.txt").read_text(encoding="utf-8")
expected = "Your session has expired \u2014 please log in again and retype the three hours of work you just lost."
assert text == expected
assert not text.endswith(("\n", "\r"))
assert 1 <= len(text) <= 199
print("Verified:", len(text), "chars")
'
```
