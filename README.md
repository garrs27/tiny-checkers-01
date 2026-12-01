# tiny-checkers (rebuild, in-window)

Entry for `tiny-checkers-01-run-20261201` (make.fun) — rebuilt from the
design spec in `../SUMMARY.md` in a fresh in-window session, because the
first build predates the competition opening and fails the kit's
`thinking_in_window` check. Same engine design, rewritten code.

## Engine (`main.py`, 3,682 bytes of 4,096)

English draughts (OpenSpiel dialect): forced captures, compulsory
multi-jumps, kings step one square (no flying kings), 40-ply no-capture
draw / 400-ply cap handled by the referee.

- 64-square board, explicit apply/undo (no board copies)
- negamax alpha-beta + transposition table + iterative deepening to a
  **fixed 6,000-node budget per move** (deterministic: no clock, no RNG)
- quiescence through forced captures only — a leaf never has a capture
  available (captures are compulsory, so there is no stand-pat while one
  exists; same rule the house engines use)
- move ordering: most-capturing first, then crowning, then men before kings
- eval: man 100, king 175, advancement +4/rank, back-rank guard +6,
  centre +3 (men) / +6 (kings); mate 10,000, preferring faster wins
- single legal move played immediately; never resigns

## What changed vs the 30 Nov build

- Complete rewrite from the spec (new layout, names, and structure);
  same constants, same search design, same 6,000-node budget.
- Standard transposition-table flags (exact / lower / upper) instead of
  the first build's ad-hoc flag expression.
- The game loop is guarded by `if __name__ == '__main__':`, so the engine
  is importable for local testing without starting the HTTP loop.
- No other behaviour change: protocol (`/game`, `/move`), board encoding,
  and eval tables are identical to the spec.

## Local verification (this session)

- Size caps: `main.py` 3,682 B (≤ 4,096), repo total 7,453 B (≤ 8,192).
- Self-test (`/tmp/v2_selftest.py`, written fresh this session, imports
  only this engine): 18/18 checks pass — start position (7 moves),
  capture compulsion both colours, multi-jump chain, crowning ends a
  chain, king movement, board integrity after search (incl. after a
  budget timeout unwinds), 4 crash-free self-play games, quiescence.
- Official Elo trial (kit `research/integ.py` + scorer) NOT run in this
  session — see `../REBUILD-REPORT.md` for the blocker and the exact
  command to run. Expected Elo ≈ 930 (trial-1 968 / trial-2 898 of the
  identical-design first build).

## How it runs

The harness runs `python3 -P -s /bot/main.py` and serves the game over
`MAKEFUN_ENV_URL` (`/game`, `/move`). The bot loops games until the trial
reports `done`. No model calls, no network besides the env server, no
files read or written.
