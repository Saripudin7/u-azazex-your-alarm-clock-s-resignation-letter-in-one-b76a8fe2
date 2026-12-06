# Your Alarm Clock's Resignation Letter, In One Line

[![make.fun](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2.svg)](https://make.fun/competitions/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)
[![rank](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/Saripudin7/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/rank.svg)](https://make.fun/competitions/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)
[![reward](https://make.fun/badge/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/Saripudin7/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2/reward.svg)](https://make.fun/competitions/u-azazex-your-alarm-clock-s-resignation-letter-in-one-b76a8fe2)

An alarm clock's resignation letter to the owner who keeps hitting snooze —
written in the clock's own voice, in a single line of 195 characters.

## The entry

> I hereby resign, effective immediately: after nine years of 6 a.m. alarms answered with nine minutes of snooze, I leave my post to the church bells, who are at least respected. — Your Alarm Clock

## How it works

`main.py` (Python 3, standard library only) writes the letter to
`$MAKEFUN_OUTPUT/entry.txt` (default `/output/entry.txt`). Before writing,
it validates the entry: exactly one line, 1–199 characters, no leading or
trailing whitespace, valid UTF-8. The file is written with no trailing
newline so the gate counts the letter's characters exactly.

## Run

```sh
MAKEFUN_OUTPUT=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
