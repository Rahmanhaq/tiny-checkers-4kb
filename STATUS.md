# STATUS — tiny-checkers-4kb

## Engine
- `main.py` 4.083 byte (batas 4.096), stdlib saja, tanpa baca file lain.
- Bitboard 32-square; tabel step/jump precomputed; ~60rb node/dtk.
- Alpha-beta + iterative deepening (depth 10) + TT + killer + history +
  capture quiescence; CAP 20.000 node/langkah; deterministik.
- Eval: nilai house (man 100, king 130) + PST + trade term.
- Draw 40 ply tanpa capture dimodelkan; cap 400 ply tidak.

## Hasil grade-local (trial-0)
- v1 mailbox: Elo 1019 (6W/10D/8L), 272,9 dtk
- v2 bitboard (CAP 20000, depth 10): Elo 1198 (6W/11D/7L), 280,2 dtk
- v3 (CAP 22000, depth 11): Elo 1169 (7W/9D/8L), 331,0 dtk
- v4 (CAP 20000, depth 11): Elo 1207 (4W/13D/7L), 322,8 dtk
- Final = v2: v3/v4 dibatalkan (depth 11 tanpa gain Elo, +43 dtk;
  timeout = skor 0). v2: depth-6 4-0, depth-8 2-6-11, nodes-32k 0-1.
- Status "nondeterministic" adalah artefak practice (house seed acak tiap
  run); entry deterministik (identik lintas hash-seed dan legal_moves
  diacak; replay tanpa cassette_miss).

## Self-play
- Bitboard vs v1: 5-0-1 / 1-0-5; A/B 4-5-3 — setara.
- Gen/eval/make: 0 mismatch di 9.991 posisi.

## Cara menjalankan
`MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py`

## Commit
- Engine: `c8873260e8a92dc0672ac2c8f8e1b3c5ac3f40cf`
- Repo: https://github.com/Rahmanhaq/tiny-checkers-4kb
Fix edit A 2026-12-01.
Fix edit B 2026-12-01.
