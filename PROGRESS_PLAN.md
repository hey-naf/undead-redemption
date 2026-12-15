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
| Thu 10 Dec | Catch-up day: collision/game-over and restart/quit landed; audit completed. | — | (catch-up) |
| Fri 11 Dec | Difficulty ramp: spawn an extra hunter every few seconds, capped at 6, with a HUD count. **Landed 11 Dec.** | `Add difficulty ramp with timed hunter spawns` | Difficulty ramp |
| Sat 12 Dec | Sprint: hold Shift to run faster, stamina drains and recovers, HUD meter added. **Landed 12 Dec.** | `Add sprint with stamina meter` | Sprint with limited stamina |
| Sun 13 Dec | Pause: P toggles a pause overlay with resume and quit. **Landed 14 Dec.** | `Add pause screen` | Pause |
| Mon 14 Dec | High-score file: persist the best score and show it on the menu and HUD. **Landed 14 Dec.** | `Persist high score and show best score` | High-score file |
| Tue 15 Dec | Game feel: hit flash, brief screen shake and a particle burst when caught. **Landed 15 Dec.** | `Add hit feedback effects` | (polish) |
| Wed 16 Dec | Art polish: moon, stars, rooftop details, puddle, barrel, cone, headlight glow, stronger lamps. **Landed 16 Dec.** | `Polish pixel-art scene and sprites` | (polish) |
| Thu 17 Dec | Balance pass: tune hunter speeds, reaches and spawn rate across difficulties. | `Balance hunter speeds and spawn rates` | (tuning) |
| Fri 18 Dec | Smoke tests for movement, collision and state transitions. | `Add smoke tests for core game logic` | (verification) |
| Sat 19 Dec | Screenshots added to the repo, linked from the README, and final fixes. **Screenshots landed 12 Dec.** | `Add gameplay screenshots to README` | (docs) |
| Sun 20 Dec | Final verification, version 1.0 README, completed progress log. | `Mark version 1.0 complete` | all core + extras |

**Buffer:** Mon 21 Dec is reserved for anything that slipped. No artificial commit
if nothing changed.

## Current state at the time of writing

- `447da26` all seven core features complete (movement, hunters, collision, timer, game over, restart/quit)
- `cf8156d` actors kept inside the playfield; danger rings now match the hit distance
- `11 Dec` difficulty ramp added: extra hunters spawn over time, capped at 6
- `12 Dec` sprint added: Shift runs faster, stamina drains/recovers, HUD meter
- `12 Dec` four screenshots added and README aligned with the lab handout
- `14 Dec` pause added: P freezes/resumes, Esc returns to menu
- `14 Dec` high score saved to `highscore.txt` and shown on menu, HUD and game over
- `15 Dec` hit feedback: red flash, screen shake and particles before the game-over panel
- `16 Dec` art polish: moon, stars, rooftop details, puddle, barrel, cone, headlight glow, stronger lamps
- Remote `main` synced; working tree clean
