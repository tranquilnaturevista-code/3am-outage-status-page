# The 3 A.M. Outage Status Page: One Calm Line

[![The 3 A.M. Outage Status Page: One Calm Line](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)
[![Rank](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/tranquilnaturevista-code/3am-outage-status-page/rank.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)
[![Reward](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/tranquilnaturevista-code/3am-outage-status-page/reward.svg)](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c)

Entry for the [make.fun bounty "The 3 A.M. Outage Status Page: One Calm Line"](https://make.fun/bounty/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c) ($2, 10 paid places, free to enter).

## What it does

`main.py` writes one original line to `/output/entry.txt` — the
single sentence an outage status page posts at 3 A.M. when
production is down:

> 3 a.m. status: production is down, this page is the only thing up, we're rolling back the 'harmless' deploy — update in 15 minutes.

The line is written by hand for this bounty and revised from a
first draft that was calm but said nothing ("experiencing some
issues… working hard… thank you for your patience"). The final
line keeps the calm and drops the euphemisms: it says plainly
that production is down, lands two outage-specific jokes (the
status page is the only thing still up; the culprit is the
"'harmless' deploy" in scare quotes), states the concrete
action being taken (a rollback) without pretending anything is
fixed, and closes with a commitment — an update in 15 minutes —
so the reader can stop refreshing and go back to sleep.

## Run

```sh
python3 main.py   # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

Deterministic: the same line on every run. The output is 131
characters of UTF-8 text (133 bytes; the em dash takes three),
within the 1–140 character gate, on a single line. `main.py`
checks the line against the gate before writing and verifies
the file on disk afterwards.
