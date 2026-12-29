# Granite & Frost — TRUE 3D Championship Curling (hand-written WebGL arena, sliding/collision physics, curl, sweeping with brush trail, AI skip, hammer & house scoring)

**4 ends · 8 stones a side per end · real curl & sweeping physics · hog-line rule ·
hammer, guards, takeouts and draws vs an AI skip · a packed 3D arena** — deliver
the granite, call the sweep, and steal the end on the last stone.

[![make.fun · best-curling-game-20261228-2125](https://make.fun/badge/best-curling-game-20261228-2125.svg)](https://make.fun/bounty/best-curling-game-20261228-2125?utm_source=github&utm_medium=readme&utm_campaign=best-curling-game-20261228-2125)
[![rank](https://make.fun/badge/best-curling-game-20261228-2125/Frank219wan/curling-game/rank.svg)](https://make.fun/bounty/best-curling-game-20261228-2125/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=best-curling-game-20261228-2125)
[![reward](https://make.fun/badge/best-curling-game-20261228-2125/Frank219wan/curling-game/reward.svg)](https://make.fun/bounty/best-curling-game-20261228-2125?utm_source=github&utm_medium=readme&utm_campaign=best-curling-game-20261228-2125)

An original curling game that plays **fully offline** in a desktop browser.
One self-contained file (`game/index.html`), zero assets, zero network
requests — the pebbled sheet, house rings, granite stones, sweepers, crowd,
floodlights and scoreboard cube are all drawn in code with hand-written WebGL.

> Entry for the make.fun bounty **"Make the best curling game"**:
> https://make.fun/bounty/best-curling-game-20261228-2125

## The match

You skip the red team against the Blue AI over **4 ends, 8 stones each**.
The sheet is seen from above with the house, both teams' stones, the
sweepers' brush trail, and the end, hammer and score always on screen.
Stones slide with friction, **curl** with your handle turn (biting harder
as they slow), collide elastically for takeouts and raises, and can be
**swept** to carry farther and straighter. Hogged stones are removed,
guards and draws set up the end, only the closest team's stones count,
and the hammer passes to the team that didn't score. The AI draws to the
button, throws guards, and hits your shot stone when you sit shot.

## How to play

Open `game/index.html` in any desktop browser (double-click works; it runs
from `file://`). Or build the bundle:

```bash
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

| Input | Action |
|---|---|
| **Mouse / ← →** | Aim (dotted preview shows the curl) |
| **Q / E** | Handle turn — how much the stone curls |
| **Hold SPACE, release** | Charge power and deliver |
| **Hold S** | **Sweep!** Less friction, straighter line, ice spray |
| **C** | Camera (follow / overhead) |
| **R** | Restart match |

SPDX-License-Identifier: MIT
