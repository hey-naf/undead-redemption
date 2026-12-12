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
| `R` | Restart after game over |
| `Esc` | Quit from menu, or return to menu during play |

Stay out of reach of the weapons. When a hunter gets close enough to hit you, the
run ends and your survival time becomes your final score.

## Features

**Status:** in development. A box is ticked when that feature is actually working.

- [x] Graphical window
- [x] Keyboard-controlled player (the zombie)
- [x] Chasing hunters, each with a different weapon (speed + reach)
- [x] Collision detection against weapon reach
- [x] On-screen survival timer (score)
- [x] Game-over screen with final score
- [x] Restart and quit

Planned extras, only after the list above is complete:

- [x] Difficulty ramp - new hunters spawn over time
- [x] Sprint with limited stamina
- [ ] High-score file
- [ ] Pause

## Interface

The game runs at 400x300 and is scaled to 800x600 with nearest-neighbour scaling
for a crisp pixel-art look (`art.py` draws the street, sprites and effects).

- **Menu:** start, settings and quit, selectable with W/S or the mouse.
- **Settings:** easy / normal / hard difficulty (changes hunter speed).
- **HUD:** survival timer, difficulty, mob count and score at the top, player
  portrait, stamina bar and controls at the bottom, and a warning when a hunter
  is close enough to strike.
- **Street:** night-time buildings, road, streetlights, a parked car and crates.

## Screenshots

Coming soon.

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
