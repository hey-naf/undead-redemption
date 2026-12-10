# Two-week delivery plan (7-20 December 2026)

Goal: finish the game in two weeks with **one small, self-contained commit per day**.
The history should read like steady human development, not one giant final dump.

## Ground rules

- Each commit leaves the game runnable. No half-implemented features.
- Each commit changes one clear thing and has a short, descriptive message.
- Tick the README feature boxes only when the feature actually works, and add a
  dated row to the Progress Log.
- Verify before pushing: `python -m py_compile main.py art.py`, then a quick
  pygame smoke test (render a frame or run the loop briefly).
- Push once at the end of each day. If a day is verification-only, commit the
  README progress-log update so the daily rhythm stays visible.

## Daily plan

| Date | Work for the day | Suggested commit message | Features ticked |
| --- | --- | --- | --- |
| Mon 7 Dec | Baseline already pushed: movement, hunters, pixel-art interface. Add this plan. | `Add two-week delivery plan` | Window, player, hunters, timer/score display |
| Tue 8 Dec | Weapon collision: end the run when a hunter is inside reach; add GAME OVER state with final score. **Landed 10 Dec.** | `Add weapon collision and game over screen` | Collision, game-over screen |
| Wed 9 Dec | R restarts from game over; Esc returns to menu from play/game over and quits from the menu. **Landed 10 Dec.** | `Add restart and quit controls` | Restart and quit |
| Thu 10 Dec | Difficulty ramp: spawn an extra hunter every few seconds, capped, with a HUD count. | `Add difficulty ramp with timed hunter spawns` | Difficulty ramp |
| Fri 11 Dec | Sprint: hold Shift to run faster, stamina drains and recovers, HUD meter added. | `Add sprint with stamina meter` | Sprint with limited stamina |
| Sat 12 Dec | Pause: P toggles a pause overlay with resume and quit. | `Add pause screen` | Pause |
| Sun 13 Dec | High-score file: persist the best score and show it on the menu and HUD. | `Persist high score and show best score` | High-score file |
| Mon 14 Dec | Game feel: hit flash, brief screen shake and a particle burst when caught. | `Add hit feedback effects` | (polish) |
| Tue 15 Dec | Art polish: more street props, sprite variation, better menu backdrop. | `Polish pixel-art scene and sprites` | (polish) |
| Wed 16 Dec | Balance pass: tune hunter speeds, reaches and spawn rate across difficulties. | `Balance hunter speeds and spawn rates` | (tuning) |
| Thu 17 Dec | Smoke tests for movement, collision and state transitions. | `Add smoke tests for core game logic` | (verification) |
| Fri 18 Dec | Screenshots added to the repo and linked from the README. | `Add gameplay screenshots to README` | (docs) |
| Sat 19 Dec | Fix issues found by the tests and clarify controls in the README. | `Fix final gameplay issues` | (fixes) |
| Sun 20 Dec | Final verification, version 1.0 README, completed progress log. | `Mark version 1.0 complete` | all core + extras |

**Buffer:** Mon 21 Dec is reserved for anything that slipped. No artificial commit
if nothing changed.

## Current state at the time of writing

- `999ef93` player movement
- `aec91b1` hunters with distinct speed/reach
- `d1fbf2a` pixel-art street, menu, settings, HUD
- `d1fbf2a` also the remote head; working tree clean
