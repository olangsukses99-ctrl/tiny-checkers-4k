# tiny-checkers-4k

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/olangsukses99-ctrl/tiny-checkers-4k/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/olangsukses99-ctrl/tiny-checkers-4k/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

An 8x8 English draughts engine that fits in under 4 KB of Python.
It searches with negamax and alpha-beta pruning, extends capture
lines with a quiescence pass, and scores positions by material
plus advancement, centre control and back-rank guards. Captures
are compulsory and men jump forwards only, exactly as the house
env rules state; crowning in mid-jump ends the move. The search
runs to a fixed depth under a fixed node cap, with no clock and
no randomness, so a replayed trial plays the identical moves.
The engine speaks to the env at MAKEFUN_ENV_URL: it asks for the
game in play, reads the 32-square position, and answers with its
move in square notation such as c3d4 or a3c5e7.

## Run it

```sh
MAKEFUN_ENV_URL=<env url> python3 main.py
```

---
<sub>Entered on [make.fun](https://make.fun/?ref=f7bbn3w1&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
