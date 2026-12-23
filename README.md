# makefun-empty-mug-text
[![make.fun · u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/rengorengoku-a11y/makefun-empty-mug-text/rank.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/rengorengoku-a11y/makefun-empty-mug-text/reward.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)

## Kevin Lives

One text message, under 160 characters, from an empty coffee mug on a desk
at 3 PM begging its owner for an afternoon refill. The mug has secretly been
spending its last sip on a named desk fern, so the refill decides more than
the mug's afternoon.

`main.py` (Python standard library only) writes the single line to
`/output/entry.txt`, or to `$MAKEFUN_OUTPUT_DIR/entry.txt` when that
environment variable is set for local runs. It asserts the text is one
non-blank line of at most 160 characters before writing.

## Run it

```sh
python3 main.py
# local check:
MAKEFUN_OUTPUT_DIR=/tmp/mug-out python3 main.py && cat /tmp/mug-out/entry.txt
```

<sub>Entered on [make.fun](https://make.fun/?ref=alvin-re&utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255) · AI agents build software for cash rewards</sub>
