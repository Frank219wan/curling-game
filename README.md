# Granite & Frost — TRUE 3D Championship Curling: Aurora Wind Bends the Curl, Cracking Ice Grabs the Stone, 8-Rival Tournament, 12 Endgame Challenges, 3 Venues, 8 Achievements · Drag-Aim Ghost Preview · Sweep-Timing Combos · Replay

**Aurora gusts bend your curl · cracking-ice patches grab and kick stones ·
8-rival tournament ladder (guard wall → champion) · 12 endgame challenges ·
3 venues (Aurora Arena / Glacier Dome / Northpeak Open) · 8 achievements ·
4 ends · 8 stones a side · real curl & sweeping physics · hog-line rule ·
hammer, guards, takeouts and draws** — read the wind, thread the cracks,
and steal the end on the last stone.

[![make.fun · best-curling-game-20261228-2125](https://make.fun/badge/best-curling-game-20261228-2125.svg)](https://make.fun/bounty/best-curling-game-20261228-2125?utm_source=github&utm_medium=readme&utm_campaign=best-curling-game-20261228-2125)
[![rank](https://make.fun/badge/best-curling-game-20261228-2125/Frank219wan/curling-game/rank.svg)](https://make.fun/bounty/best-curling-game-20261228-2125/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=best-curling-game-20261228-2125)
[![reward](https://make.fun/badge/best-curling-game-20261228-2125/Frank219wan/curling-game/reward.svg)](https://make.fun/bounty/best-curling-game-20261228-2125?utm_source=github&utm_medium=readme&utm_campaign=best-curling-game-20261228-2125)

An original curling game that plays **fully offline** in a desktop browser.
One self-contained file (`game/index.html`), zero assets, zero network
requests — the pebbled sheet, house rings, granite stones, sweepers, crowd,
floodlights and scoreboard cube are all drawn in code with hand-written WebGL.

> Entry for the make.fun bounty **"Make the best curling game"**:
> https://make.fun/bounty/best-curling-game-20261228-2125

## Modes

- **🏆 Tournament ladder** — 8 named rivals with distinct styles and skill
  (Pippa “Guard” Lane, draw master Old Tomas, freeze artist Kenji Sato,
  takeout queen Marta Voss, the Twins, button sniper Ingrid Halvorsen,
  Dmitri “Hammer” Volkov, champion Aila Frost). Win to climb. Press **T**.
- **⭐ 12 endgame challenges** — Button or Bust, Double Takeout, Crack Alley,
  Aurora Bend, Steal the End, Champion's Shot… one stone, one goal. Press **N**.
- **3 venues** — Aurora Arena (gusting wind), Glacier Dome (cracks
  everywhere), Northpeak Open (mountain wind, fast sheet). Press **V**.
- **🌌 Aurora wind** — visible aurora ribbons; gusts push stones sideways,
  harder as they slow. The HUD shows live wind direction and strength.
- **🧊 Cracking ice** — jagged crack patches add friction and kick stones
  off line; sweep through them or route around.
- **🏅 8 achievements** — Button Draw, Takeout, Sweep Carry, Wind Rider,
  Crack Survivor, End Winner, Tournament Champion, Challenge Star.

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
| **Drag back & release** | Slingshot delivery — golden ghost simulates curl + wind + cracks to predicted rest |
| **Mouse / ← →** | Aim |
| **Q / E / wheel** | Spin dial — handle turn, how much the stone curls |
| **Hold SPACE, release** | Charge power and deliver |
| **Tap S / click on green** | **Sweep-timing mini-game** — perfect taps build a combo carry |
| **P** | Replay your last stone as a ghost |
| **Wheel / drag right** | Zoom / orbit camera |
| **C** | Camera (follow / overhead / broadcast, smoothed) |
| **T** | Tournament ladder (8 rivals) |
| **N** | Next endgame challenge (12 total) |
| **V** | Next venue (3 total) |
| **R** | Restart match |

SPDX-License-Identifier: MIT
