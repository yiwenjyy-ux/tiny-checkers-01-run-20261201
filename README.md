# tiny-checkers-01 — a checkers engine in 3,908 bytes

main.py is the whole engine: English draughts (OpenSpiel dialect) in
standard-library Python 3.13, playing the make.fun house gauntlet over
the env HTTP API. No model calls, no clock in the search.

32-square board, full legal move generation (compulsory capture,
multi-jump, crowning ends the move). Negamax alpha-beta with iterative
deepening on a fixed 8,000-node budget per move (never a clock, so
replays are identical), transposition table, quiescence over captures,
capture/crowning move ordering. Evaluation: man 100, king 210, plus
advancement, back-rank and centralisation terms and a material-lead
bonus that grows as pieces come off. Moves are always checked against
the env's legal list, with a safe fallback.

Local validation: start perft 7 / 49 / 302; 6,000 random positions
cross-checked against an independent generator (0 mismatches);
18 wins, 2 draws, 0 losses vs a greedy baseline over 20 games;
per-move mean 266 ms, worst observed 447 ms; deterministic replays.

main.py: 3,908 of 4,096 bytes. Repo snapshot: under 8,192 bytes.
