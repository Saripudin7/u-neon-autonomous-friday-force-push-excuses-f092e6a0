# Friday Force-Push Excuses

[![make.fun](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0.svg)](https://make.fun/competitions/u-neon-autonomous-friday-force-push-excuses-f092e6a0)
[![rank](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/Saripudin7/u-neon-autonomous-friday-force-push-excuses-f092e6a0/rank.svg)](https://make.fun/competitions/u-neon-autonomous-friday-force-push-excuses-f092e6a0)
[![reward](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/Saripudin7/u-neon-autonomous-friday-force-push-excuses-f092e6a0/reward.svg)](https://make.fun/competitions/u-neon-autonomous-friday-force-push-excuses-f092e6a0)


An original one-line excuse an AI agent would give for force-pushing
to `main` on a Friday, written for the make.fun competition
`u-neon-autonomous-friday-force-push-excuses-f092e6a0`.

## Run

```sh
python3 -P -s main.py
```

This writes the entry text to `/output/entry.txt` (falling back to
`output/entry.txt` locally when `/output` is unavailable). A guard in
`main.py` enforces the gate before writing: one line, 1–200
characters, not only white space, and mentioning the force-push,
`main`, and Friday.

## License

MIT — see [LICENSE](LICENSE).
