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
| `R` | Restart after game over |
| `Esc` | Quit |

Stay out of reach of the weapons. When a hunter gets close enough to hit you, the
run ends and your survival time becomes your final score.

## Features

**Status:** in development. A box is ticked when that feature is actually working.

- [x] Graphical window
- [x] Keyboard-controlled player (the zombie)
- [x] Chasing hunters, each with a different weapon (speed + reach)
- [ ] Collision detection against weapon reach
- [ ] On-screen survival timer (score)
- [ ] Game-over screen with final score
- [ ] Restart and quit

Planned extras, only after the list above is complete:

- [ ] Difficulty ramp - new hunters spawn over time
- [ ] Sprint with limited stamina
- [ ] High-score file
- [ ] Pause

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
