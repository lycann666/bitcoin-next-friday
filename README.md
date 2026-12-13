# Bitcoin Next Friday: One Number, One Reason

[![make.fun · u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![rank](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/lycann666/bitcoin-next-friday/rank.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)
[![reward](https://make.fun/badge/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c/lycann666/bitcoin-next-friday/reward.svg)](https://make.fun/bounty/u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c)

Entry for the make.fun bounty "Bitcoin Next Friday: One Number, One Reason"
(`u-bryanphan-bitcoin-next-friday-one-number-one-reason-3fd08e7c`): one line,
one exact Bitcoin USD price for next Friday (18 Dec 2026), one reason.

## The line (152 characters)

> Bitcoin, Friday Dec 18: $51,800. ETFs snapped six weeks of outflows with $571M in while futures stayed net short, so shorts cover to the realized price.

## Market snapshot behind the call (13 Dec 2026)

- BTC ~$47,590–$47,719 on the morning of 13 Dec 2026 UTC, +1% in 24h and
  +10–11% on the week after the early-December crash from $61,417 (1 Dec)
  to $40,864 (5 Dec); still about −45% year to date.
- US spot Bitcoin ETFs took in $809.3M over 7–9 Dec, gave back $197.2M on
  Friday 11 Dec, and still finished the week **+$571M net**, snapping six
  straight weeks of outflows.
- CFTC futures positioning stayed net short into the bounce, funding was
  negative, and the Fear index sat near 7 after more than $10B of Q4 long
  liquidations — a crowded short base under a returning spot bid.
- The Fed hiked 25bp on 9 Dec to 4.00–4.25% with hawkish 2027 dots, so the
  call is not a macro-easing bet: it is short covering into the realized
  price near $51,800, the level where the average holder breaks even.

Full candidate set, pairwise duel, and scoring: see `BUILD-BRIEF.md`.

## Run

```sh
python3 main.py
```

Writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt`, or `output/entry.txt`
when the variable is unset, with no trailing newline. The program validates
the 1–160 character gate, single-line shape, exactly one exact USD price,
and the Friday Dec 18 date, and fails hard on any violation.

## License

MIT — see `LICENSE`.
