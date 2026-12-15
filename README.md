# Undead Redemption

**Name:** Nafew Yeasin
**Student ID:** 11230321355
**Course:** CSE 4108 - Computer Graphics and Multimedia System Lab
**Section:** 7C

## About the Game

You are a zombie who got caught. The mob is coming - pitchforks, shovels, machetes -
and you have to run. Survive as long as you can.

A 2D top-down survival game written in Python with pygame. Every hunter carries a
different weapon, and each weapon has its own speed and reach: a knife is fast but
short, a pitchfork is slow but dangerous from far away.

## How to Play

| Key | Action |
| --- | --- |
| `W` `A` `S` `D` / Arrow keys | Move the zombie |
| `Shift` | Sprint while stamina lasts |
| `P` | Pause or resume |
| `R` | Restart after game over |
| `Esc` | Quit from menu, or return to menu during play |

Stay out of reach of the weapons. When a hunter gets close enough to hit you, the
run ends and your survival time becomes your final score.

## Features

All features below are implemented in the current version.

**Core gameplay**
- Graphical 800x600 pygame window (400x300 pixel-art view scaled 2x)
- Keyboard-controlled zombie (WASD or arrow keys)
- Three hunter types - knife, shovel and pitchfork - with different speed and reach
- Hunters chase the zombie and stop when inside weapon range
- Collision detection against weapon reach; the killer weapon is shown on game over
- Survival timer and score shown on screen
- Game-over screen with final score and survival time
- `R` restarts the run; `Esc` returns to menu or quits

**Interface and extras**
- Pixel-art night street with buildings, windows, moon, stars, road, streetlights, a parked car, crates, a puddle, an oil barrel and a traffic cone
- Start menu with keyboard and mouse selection
- Settings screen with Easy / Normal / Hard difficulty (scales hunter speed)
- Difficulty ramp: extra hunters spawn over time, capped at six, with a mob counter in the HUD
- Sprint with stamina meter (`Shift`): faster movement, stamina drain/recovery and exhaustion lock
- HUD with timer, difficulty, mob count, score, player portrait, stamina bar and danger warning
- Pause: `P` freezes the run and shows an overlay; `P` resumes, `Esc` returns to menu
- High-score file: best score saved to `highscore.txt` and shown on menu, HUD and game over
- Hit feedback: red flash, brief screen shake and blood particles when a hunter catches you
- Sprites drawn in code with pixel-art shapes; no external assets required

Optional extras not implemented: sound effects, two-player mode.

## Interface

The game runs at 400x300 and is scaled to 800x600 with nearest-neighbour scaling
for a crisp pixel-art look (`art.py` draws the street, sprites and effects).

- **Menu:** start, settings and quit, selectable with W/S or the mouse.
- **Settings:** easy / normal / hard difficulty (changes hunter speed).
- **HUD:** survival timer, difficulty, mob count and score at the top, player
  portrait, stamina bar and controls at the bottom, and a warning when a hunter
  is close enough to strike.
- **Street:** night-time buildings, road, streetlights, a parked car, crates, a puddle, an oil barrel and a traffic cone.

## Screenshots

![Gameplay](gameplay.png)

![Hit](hit.png)

![Menu](menu.png)

![Settings](settings.png)

![Paused](pause.png)

![Game Over](gameover.png)

## How to Run

Requires Python 3 and pygame.

```bash
pip install pygame
python main.py
```

## Progress Log

| Week | Date | Progress |
| --- | --- | --- |
| 1 | 2026-11-22 | Repository created, project README written |
| 3 | 2026-12-01 | First playable slice: pygame window and keyboard-controlled zombie |
| 3 | 2026-12-07 | Hunters added with knife, shovel and pitchfork speed/reach |
| 3 | 2026-12-07 | Pixel-art street, menu, settings and HUD added |
| 3 | 2026-12-10 | Weapon collision and game-over screen (8 Dec work caught up) |
| 3 | 2026-12-10 | R restart and Esc menu/quit controls (9 Dec work caught up) |
| 3 | 2026-12-11 | Difficulty ramp: extra hunters spawn over time, HUD shows mob size |
| 3 | 2026-12-12 | Sprint added with stamina drain, recovery and HUD meter |
| 3 | 2026-12-12 | README aligned with lab requirements; screenshots added |
| 3 | 2026-12-14 | Pause overlay added (13 Dec work caught up) |
| 3 | 2026-12-14 | High score saved to file and shown on menu, HUD and game over |
| 3 | 2026-12-15 | Hit feedback added: flash, screen shake and particle burst |
| 3 | 2026-12-16 | Art polish: moon, stars, puddle, barrel, cone, headlight glow, stronger lamps |
