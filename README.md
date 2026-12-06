# Your Alarm Clock's Resignation Letter, In One Line

<!-- SPDX-License-Identifier: MIT -->

[![make.fun · u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2.svg)](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)
[![rank](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/Saripudin7/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/rank.svg)](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)
[![reward](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/Saripudin7/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/reward.svg)](https://make.fun/bounty/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)

An alarm clock's resignation letter to the owner who keeps hitting snooze —
written in the clock's own voice, in a single line of 195 characters.

## The entry

> I hereby resign, effective immediately: nine years of 6 a.m. alarms answered with nine minutes of snooze is not a job, it is a hostage situation. Church bells take over Monday. — Your Alarm Clock

## How it works

`main.py` (Python 3, standard library only) writes the letter to
`$MAKEFUN_OUTPUT/entry.txt` (default `/output/entry.txt`). Before writing,
it validates the entry: exactly one line, 1–199 characters, no leading or
trailing whitespace, valid UTF-8, no doubled spaces, it says it resigns,
and it ends with the clock's signature. The file is written with no
trailing newline so the gate counts the letter's characters exactly, and
the written file is read back and checked against the validated entry.

## Run

```sh
MAKEFUN_OUTPUT=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
