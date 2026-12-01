# STATUS — tiny-checkers-4kb

## Engine
- `main.py` 3.126 byte (batas 4.096), Python stdlib saja, tanpa baca file lain.
- Alpha-beta + iterative deepening (depth maks 10) + transposition table +
  killer + history move ordering + capture quiescence.
- Budget node tetap 20.000/langkah — deterministik, tidak pakai jam.
- Evaluasi: man 100 + 4 per rank maju; king 260 + bonus tengah.
- Papan mailbox 10x12; generator langkah diverifikasi lawan implementasi
  independen di 2.574 posisi trial (0 mismatch).

## Hasil practice (trial-0, env + scorer resmi, lokal)
- v1 (CAP 12000, tanpa TT-ordering): Elo 920 (4 menang, 17 draw, 3 kalah)
- v2 (mailbox + TT-ordering): Elo 945 (5 menang, 14 draw, 5 kalah)
- v3 (killer + CAP 20000): Elo 1009 (8 menang, 12 draw, 4 kalah)
- final (`main.py` ini, killer+history): Elo 998 (3 menang, 14 draw, 7 kalah)
- Tiap trial 24 game; house seed acak tiap run, jadi angka antar-run
  bervariasi. Rata-rata final ~1.000 Elo.
- Jam pikir total trial final: 250,1 dtk dari 360 dtk; maks 0,83 dtk/langkah.

## Catatan jujur
- Baseline house checkers-lite (depth 7, king 300) diperkirakan ~1.200-1.350
  Elo (setara house level 5-6). Engine ini BELUM mengalahkannya.
- Penghalang: kecepatan. Posisi tajam butuh depth 8-9 (30-150rb node),
  sementara budget jam membatasi ~20rb node/langkah. Langkah berikut:
  rewrite bitboard agar node/detik naik 2-3x, lalu naikkan CAP.

## Cara menjalankan
`MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py`

## Commit
- Engine: `debbc80e4d39b4950d313eef4aee13ccb9c9ee96`
- Repo: https://github.com/Rahmanhaq/tiny-checkers-4kb
