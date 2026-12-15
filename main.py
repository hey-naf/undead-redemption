"""Undead Redemption - a 2D top-down survival game.

You are the zombie. Hunters with different weapons chase you through a
night-time street. Survive as long as you can.
"""

import math
import random
from dataclasses import dataclass
from pathlib import Path

import pygame

from art import (
    ACTORS,
    OUTLINE,
    VIEW_H,
    VIEW_W,
    draw_actor,
    draw_reach,
    draw_world,
)

WIDTH, HEIGHT = VIEW_W, VIEW_H
SCALE = 2
FPS = 60
PLAYER_SPEED = 110  # pixels per second at 400x300
PLAYER_RADIUS = 7

# Keep actors clear of the 25px top HUD and 30px bottom HUD.
FIELD_LEFT = 14
FIELD_RIGHT = WIDTH - 14
FIELD_TOP = 36
FIELD_BOTTOM = HEIGHT - 40

DIFFICULTIES = ("EASY", "NORMAL", "HARD")
SPEED_SCALE = {"EASY": 0.8, "NORMAL": 1.0, "HARD": 1.25}

HIGHSCORE_FILE = Path(__file__).with_name("highscore.txt")
HIT_DURATION = 0.35  # seconds of flash, shake and particles before game-over panel

SPRINT_MULTIPLIER = 1.65
STAMINA_MAX = 100.0
STAMINA_DRAIN = 30.0  # per second while sprinting
STAMINA_REGEN = 20.0  # per second while not sprinting
STAMINA_RECOVER = 30.0  # stamina needed to sprint again after exhaustion

MAX_HUNTERS = 6
SPAWN_INTERVAL = {"EASY": 14.0, "NORMAL": 10.0, "HARD": 7.0}
WEAPON_SPECS = {
    "knife": (72, 13),
    "shovel": (55, 19),
    "pitchfork": (40, 29),
}
SPAWN_POINTS = (
    (24, 44),
    (376, 44),
    (24, 252),
    (376, 252),
    (200, 40),
    (200, 256),
    (16, 150),
    (384, 150),
)

HUD_BG = (16, 18, 20)
HUD_LINE = (72, 76, 70)
TEXT = (214, 220, 210)
DIM = (146, 152, 144)
GOLD = (244, 204, 96)
RED = (222, 80, 74)


@dataclass
class Hunter:
    pos: pygame.Vector2
    speed: float  # pixels per second
    reach: float  # weapon reach in pixels
    weapon: str
    color: tuple[int, int, int]


@dataclass
class Particle:
    pos: pygame.Vector2
    vel: pygame.Vector2
    life: float


def make_hunter(weapon, position, difficulty="NORMAL"):
    """Build one hunter at a position, scaled for the chosen difficulty."""
    speed, reach = WEAPON_SPECS[weapon]
    return Hunter(
        pygame.Vector2(*position),
        speed * SPEED_SCALE[difficulty],
        reach,
        weapon,
        ACTORS[weapon]["cloth"],
    )


def create_hunters(difficulty="NORMAL"):
    """Return the starting mob: a quick knife, a shovel and a long pitchfork."""
    starters = (
        ("knife", (54, 56)),
        ("shovel", (344, 64)),
        ("pitchfork", (198, 252)),
    )
    return [make_hunter(weapon, position, difficulty) for weapon, position in starters]


def spawn_hunter(hunters, player_pos, difficulty="NORMAL"):
    """Add one hunter at an edge point that is not right on top of the player."""
    candidates = [
        point
        for point in SPAWN_POINTS
        if pygame.Vector2(point).distance_to(player_pos) > 90
    ]
    if not candidates:
        candidates = list(SPAWN_POINTS)
    position = random.choice(candidates)
    weapon = random.choice(tuple(WEAPON_SPECS))
    hunters.append(make_hunter(weapon, position, difficulty))


def input_direction(pressed):
    """Return the held movement direction, cancelling opposite keys."""
    dx = int(pressed[pygame.K_RIGHT] or pressed[pygame.K_d]) - int(
        pressed[pygame.K_LEFT] or pressed[pygame.K_a]
    )
    dy = int(pressed[pygame.K_DOWN] or pressed[pygame.K_s]) - int(
        pressed[pygame.K_UP] or pressed[pygame.K_w]
    )
    return dx, dy


def move_player(pos, pressed, dt, sprint=False):
    """Move the zombie from held keys, keeping it inside the street."""
    dx, dy = input_direction(pressed)

    if dx or dy:
        direction = pygame.Vector2(dx, dy).normalize()
        speed = PLAYER_SPEED * (SPRINT_MULTIPLIER if sprint else 1.0)
        pos += direction * speed * dt

    pos.x = max(FIELD_LEFT, min(pos.x, FIELD_RIGHT))
    pos.y = max(FIELD_TOP, min(pos.y, FIELD_BOTTOM))


def update_stamina(stamina, sprinting, dt):
    """Drain stamina while sprinting, recover it otherwise."""
    if sprinting:
        return max(0.0, stamina - STAMINA_DRAIN * dt)
    return min(STAMINA_MAX, stamina + STAMINA_REGEN * dt)


def move_hunters(hunters, player_pos, dt):
    """Chase the zombie, stopping once a hunter is in weapon range."""
    for hunter in hunters:
        direction = player_pos - hunter.pos
        distance = direction.length()
        if distance > hunter.reach:
            step = min(hunter.speed * dt, distance - hunter.reach)
            hunter.pos += direction.normalize() * step
        hunter.pos.x = max(FIELD_LEFT, min(hunter.pos.x, FIELD_RIGHT))
        hunter.pos.y = max(FIELD_TOP, min(hunter.pos.y, FIELD_BOTTOM))


def font(size):
    return pygame.font.Font(None, size)


def format_time(seconds):
    whole = int(seconds)
    return f"{whole // 60:02d}:{whole % 60:02d}"


def load_high_score():
    """Read the saved best score; a missing or bad file means zero."""
    try:
        return max(0, int(HIGHSCORE_FILE.read_text(encoding="utf-8").strip()))
    except (OSError, ValueError):
        return 0


def save_high_score(score):
    """Persist the best score next to main.py; ignore write failures."""
    try:
        HIGHSCORE_FILE.write_text(str(score), encoding="utf-8")
    except OSError:
        pass


def make_burst(pos):
    """Create a short burst of blood-coloured particles at the hit point."""
    particles = []
    for _ in range(12):
        angle = random.uniform(0, math.tau)
        speed = random.uniform(35, 95)
        direction = pygame.Vector2(math.cos(angle), math.sin(angle))
        particles.append(
            Particle(pos.copy(), direction * speed, random.uniform(0.18, 0.36))
        )
    return particles


def update_particles(particles, dt):
    """Move and age the hit particles."""
    for particle in particles:
        particle.pos += particle.vel * dt
        particle.life -= dt


def draw_hit_effects(surface, particles, hit_age):
    """Red impact flash plus the remaining particle burst."""
    alpha = int(150 * max(0.0, 1.0 - hit_age / HIT_DURATION))
    if alpha > 0:
        flash = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
        flash.fill((220, 42, 42, alpha))
        surface.blit(flash, (0, 0))
    for particle in particles:
        if particle.life > 0:
            pygame.draw.rect(
                surface,
                (190, 48, 48),
                (round(particle.pos.x), round(particle.pos.y), 3, 3),
            )


def draw_hud(surface, elapsed, danger, difficulty, ticks, hunter_count, stamina, best):
    """Top score strip plus player portrait and controls at the bottom."""
    pygame.draw.rect(surface, HUD_BG, (0, 0, WIDTH, 25))
    pygame.draw.rect(surface, HUD_LINE, (0, 25, WIDTH, 1))

    left = font(13).render(f"SURV {format_time(elapsed)}", True, TEXT)
    middle = font(11).render(f"{difficulty}  {hunter_count}/{MAX_HUNTERS}", True, DIM)
    right = font(13).render(f"SCORE {int(elapsed * 10):04d}", True, GOLD)
    surface.blit(left, (8, 6))
    surface.blit(middle, (WIDTH // 2 - middle.get_width() // 2, 8))
    surface.blit(right, (WIDTH - right.get_width() - 8, 6))

    bottom = HEIGHT - 30
    pygame.draw.rect(surface, HUD_BG, (0, bottom, WIDTH, 30))
    pygame.draw.rect(surface, HUD_LINE, (0, bottom, WIDTH, 1))

    # Small pixel portrait of the player.
    pygame.draw.rect(surface, OUTLINE, (8, bottom + 7, 15, 17))
    pygame.draw.rect(surface, (126, 178, 106), (10, bottom + 9, 11, 8))
    pygame.draw.rect(surface, (48, 58, 42), (10, bottom + 9, 11, 2))
    pygame.draw.rect(surface, OUTLINE, (12, bottom + 13, 2, 1))
    pygame.draw.rect(surface, OUTLINE, (17, bottom + 13, 2, 1))
    pygame.draw.rect(surface, (150, 52, 56), (14, bottom + 16, 3, 1))
    pygame.draw.rect(surface, (66, 84, 72), (10, bottom + 18, 11, 4))

    surface.blit(font(12).render("ZOMBIE", True, GOLD), (29, bottom + 5))
    surface.blit(font(10).render(f"BEST {best:04d}", True, DIM), (29, bottom + 18))

    surface.blit(font(9).render("STAMINA", True, DIM), (96, bottom + 3))
    bar_x, bar_y, bar_w, bar_h = 96, bottom + 14, 104, 6
    pygame.draw.rect(surface, OUTLINE, (bar_x - 1, bar_y - 1, bar_w + 2, bar_h + 2))
    pygame.draw.rect(surface, (34, 38, 34), (bar_x, bar_y, bar_w, bar_h))
    fill = int(bar_w * stamina / STAMINA_MAX)
    if stamina > 40:
        bar_color = (126, 178, 106)
    elif stamina > 15:
        bar_color = GOLD
    else:
        bar_color = RED
    if fill > 0:
        pygame.draw.rect(surface, bar_color, (bar_x, bar_y, fill, bar_h))

    hint = font(10).render("WASD MOVE   ESC MENU", True, DIM)
    surface.blit(hint, (WIDTH - hint.get_width() - 8, bottom + 10))

    if danger and ticks % 40 < 25:
        warning = font(14).render("! HUNTER IN RANGE !", True, RED)
        surface.blit(warning, (WIDTH // 2 - warning.get_width() // 2, 34))


def draw_game(surface, pos, hunters, elapsed, difficulty, ticks, facing, stamina, best):
    draw_world(surface, ticks)

    for hunter in hunters:
        draw_reach(
            surface,
            hunter.pos.x,
            hunter.pos.y,
            hunter.reach + PLAYER_RADIUS,
            hunter.color,
        )
    for hunter in hunters:
        toward_player = 1 if pos.x >= hunter.pos.x else -1
        draw_actor(
            surface, hunter.pos.x, hunter.pos.y, hunter.weapon, toward_player, ticks
        )
    draw_actor(surface, pos.x, pos.y, "zombie", facing, ticks)

    danger = any(
        hunter.pos.distance_to(pos) <= hunter.reach + 18 for hunter in hunters
    )
    draw_hud(surface, elapsed, danger, difficulty, ticks, len(hunters), stamina, best)


def draw_pause(surface, ticks):
    """Dark overlay shown while the run is paused."""
    shade = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    shade.fill((0, 0, 0, 155))
    surface.blit(shade, (0, 0))

    panel = pygame.Rect(70, 100, 260, 96)
    pygame.draw.rect(surface, HUD_BG, panel)
    pygame.draw.rect(surface, GOLD, panel, 2)

    title = font(24).render("PAUSED", True, GOLD)
    surface.blit(title, (WIDTH // 2 - title.get_width() // 2, 116))
    note = font(11).render("THE MOB IS WAITING", True, DIM)
    surface.blit(note, (WIDTH // 2 - note.get_width() // 2, 148))
    footer = font(11).render("P RESUME     ESC MENU", True, TEXT)
    surface.blit(footer, (WIDTH // 2 - footer.get_width() // 2, 170))


def draw_game_over(surface, score, survived, cause, ticks, best, new_best):
    """End-of-run screen with the final score and what caught the zombie."""
    draw_world(surface, ticks)
    shade = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    shade.fill((0, 0, 0, 200))
    surface.blit(shade, (0, 0))

    panel = pygame.Rect(52, 62, 296, 164)
    pygame.draw.rect(surface, HUD_BG, panel)
    pygame.draw.rect(surface, RED, panel, 2)

    title = font(28).render("GAME OVER", True, RED)
    surface.blit(title, (WIDTH // 2 - title.get_width() // 2, 78))
    note = font(11).render(f"CAUGHT BY A {cause.upper()}", True, DIM)
    surface.blit(note, (WIDTH // 2 - note.get_width() // 2, 112))

    score_text = font(18).render(f"FINAL SCORE {score:04d}", True, GOLD)
    surface.blit(score_text, (WIDTH // 2 - score_text.get_width() // 2, 138))
    time_text = font(12).render(f"SURVIVED {format_time(survived)}", True, TEXT)
    surface.blit(time_text, (WIDTH // 2 - time_text.get_width() // 2, 168))
    if new_best:
        best_text = font(10).render("NEW BEST!", True, GOLD)
    else:
        best_text = font(10).render(f"BEST {best:04d}", True, DIM)
    surface.blit(best_text, (WIDTH // 2 - best_text.get_width() // 2, 181))

    footer = font(11).render("R RESTART     ESC MENU", True, DIM)
    surface.blit(footer, (WIDTH // 2 - footer.get_width() // 2, 196))
    return []


def draw_menu(surface, selected, ticks, best):
    """Title screen. Returns clickable (option index, rect) pairs."""
    draw_world(surface, ticks)
    shade = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    shade.fill((0, 0, 0, 165))
    surface.blit(shade, (0, 0))

    title = font(28).render("UNDEAD REDEMPTION", True, GOLD)
    surface.blit(title, (WIDTH // 2 - title.get_width() // 2, 54))
    subtitle = font(11).render("THE MOB IS COMING. KEEP RUNNING.", True, DIM)
    surface.blit(subtitle, (WIDTH // 2 - subtitle.get_width() // 2, 88))
    best_text = font(11).render(f"BEST {best:04d}", True, GOLD)
    surface.blit(best_text, (WIDTH // 2 - best_text.get_width() // 2, 108))

    labels = ("START GAME", "SETTINGS", "QUIT")
    rects = []
    for index, label in enumerate(labels):
        y = 130 + index * 30
        color = GOLD if index == selected else TEXT
        prefix = "> " if index == selected else "  "
        text = font(16).render(prefix + label, True, color)
        rect = surface.blit(text, (WIDTH // 2 - 70, y))
        rects.append((index, rect.inflate(24, 8)))

    footer = font(10).render("W/S SELECT     ENTER CONFIRM", True, DIM)
    surface.blit(footer, (WIDTH // 2 - footer.get_width() // 2, HEIGHT - 42))
    return rects


def draw_settings(surface, difficulty, ticks):
    """Settings screen. Returns clickable (action, rect) pairs."""
    draw_world(surface, ticks)
    shade = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    shade.fill((0, 0, 0, 180))
    surface.blit(shade, (0, 0))

    title = font(24).render("SETTINGS", True, GOLD)
    surface.blit(title, (WIDTH // 2 - title.get_width() // 2, 46))

    surface.blit(font(13).render("DIFFICULTY", True, TEXT), (66, 112))
    value = font(16).render(f"< {difficulty} >", True, GOLD)
    value_rect = surface.blit(value, (200, 108))

    hint = font(10).render("A / D TO CHANGE", True, DIM)
    surface.blit(hint, (WIDTH // 2 - hint.get_width() // 2, 142))

    surface.blit(font(12).render("CONTROLS", True, TEXT), (66, 178))
    controls = (
        "WASD / ARROWS   MOVE",
        "SHIFT           SPRINT",
        "P               PAUSE",
        "R               RESTART",
        "ESC              MENU",
    )
    for row, line in enumerate(controls):
        surface.blit(font(11).render(line, True, DIM), (80, 190 + row * 13))

    back = font(14).render("BACK", True, TEXT)
    back_rect = surface.blit(back, (WIDTH // 2 - back.get_width() // 2, 260))
    return [
        ("difficulty", value_rect.inflate(16, 8)),
        ("back", back_rect.inflate(30, 10)),
    ]


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH * SCALE, HEIGHT * SCALE))
    pygame.display.set_caption("Undead Redemption")
    clock = pygame.time.Clock()
    view = pygame.Surface((WIDTH, HEIGHT))

    state = "MENU"
    menu_index = 0
    difficulty = "NORMAL"
    pos = pygame.Vector2(WIDTH / 2, HEIGHT / 2)
    hunters = create_hunters(difficulty)
    elapsed = 0.0
    spawn_timer = 0.0
    stamina = STAMINA_MAX
    sprint_locked = False
    final_score = 0
    final_time = 0.0
    cause = ""
    high_score = load_high_score()
    new_best = False
    hit_age = 0.0
    hit_pos = pygame.Vector2()
    particles = []
    ticks = 0
    facing = 1
    menu_rects = []
    settings_rects = []
    running = True

    def start_game():
        nonlocal pos, hunters, elapsed, spawn_timer, stamina, sprint_locked
        nonlocal hit_age, hit_pos, particles, facing, state
        pos = pygame.Vector2(WIDTH / 2, HEIGHT / 2)
        hunters = create_hunters(difficulty)
        elapsed = 0.0
        spawn_timer = 0.0
        stamina = STAMINA_MAX
        sprint_locked = False
        hit_age = 0.0
        hit_pos = pygame.Vector2()
        particles = []
        facing = 1
        state = "PLAYING"

    while running:
        dt = clock.tick(FPS) / 1000.0
        ticks += 1

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.MOUSEBUTTONDOWN:
                x, y = event.pos[0] // SCALE, event.pos[1] // SCALE
                if state == "MENU":
                    for index, rect in menu_rects:
                        if rect.collidepoint(x, y):
                            menu_index = index
                            if index == 0:
                                start_game()
                            elif index == 1:
                                state = "SETTINGS"
                            else:
                                running = False
                            break
                elif state == "SETTINGS":
                    for action, rect in settings_rects:
                        if rect.collidepoint(x, y):
                            if action == "difficulty":
                                index = DIFFICULTIES.index(difficulty)
                                difficulty = DIFFICULTIES[(index + 1) % 3]
                            else:
                                state = "MENU"
                            break

            elif event.type == pygame.KEYDOWN:
                if state == "MENU":
                    if event.key in (pygame.K_w, pygame.K_UP):
                        menu_index = (menu_index - 1) % 3
                    elif event.key in (pygame.K_s, pygame.K_DOWN):
                        menu_index = (menu_index + 1) % 3
                    elif event.key == pygame.K_ESCAPE:
                        running = False
                    elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                        if menu_index == 0:
                            start_game()
                        elif menu_index == 1:
                            state = "SETTINGS"
                        else:
                            running = False
                elif state == "SETTINGS":
                    if event.key in (
                        pygame.K_a,
                        pygame.K_LEFT,
                        pygame.K_d,
                        pygame.K_RIGHT,
                    ):
                        delta = -1 if event.key in (pygame.K_a, pygame.K_LEFT) else 1
                        index = DIFFICULTIES.index(difficulty)
                        difficulty = DIFFICULTIES[(index + delta) % 3]
                    elif event.key in (pygame.K_RETURN, pygame.K_SPACE, pygame.K_ESCAPE):
                        state = "MENU"
                elif state == "PLAYING":
                    if event.key == pygame.K_p:
                        state = "PAUSED"
                    elif event.key == pygame.K_ESCAPE:
                        state = "MENU"
                elif state == "PAUSED":
                    if event.key == pygame.K_p:
                        state = "PLAYING"
                    elif event.key == pygame.K_ESCAPE:
                        state = "MENU"
                elif state == "GAME_OVER":
                    if event.key == pygame.K_r:
                        start_game()
                    elif event.key == pygame.K_ESCAPE:
                        state = "MENU"

        if state == "PLAYING":
            pressed = pygame.key.get_pressed()
            if pressed[pygame.K_RIGHT] or pressed[pygame.K_d]:
                facing = 1
            elif pressed[pygame.K_LEFT] or pressed[pygame.K_a]:
                facing = -1

            dx, dy = input_direction(pressed)
            moving = bool(dx or dy)
            wants_sprint = pressed[pygame.K_LSHIFT] or pressed[pygame.K_RSHIFT]
            if stamina <= 0:
                sprint_locked = True
            elif sprint_locked and stamina >= STAMINA_RECOVER:
                sprint_locked = False
            sprinting = (
                wants_sprint and moving and not sprint_locked and stamina > 0
            )

            move_player(pos, pressed, dt, sprinting)
            move_hunters(hunters, pos, dt)
            elapsed += dt
            stamina = update_stamina(stamina, sprinting, dt)

            hit = next(
                (
                    hunter
                    for hunter in hunters
                    if hunter.pos.distance_to(pos) <= hunter.reach + PLAYER_RADIUS
                ),
                None,
            )
            if hit is not None:
                final_score = int(elapsed * 10)
                final_time = elapsed
                cause = hit.weapon
                new_best = final_score > high_score
                if new_best:
                    high_score = final_score
                    save_high_score(high_score)
                hit_age = 0.0
                hit_pos = pos.copy()
                particles = make_burst(pos)
                state = "GAME_OVER"

            spawn_timer += dt
            if (
                state == "PLAYING"
                and len(hunters) < MAX_HUNTERS
                and spawn_timer >= SPAWN_INTERVAL[difficulty]
            ):
                spawn_hunter(hunters, pos, difficulty)
                spawn_timer = 0.0

        elif state == "GAME_OVER":
            hit_age += dt
            update_particles(particles, dt)

        if state == "MENU":
            menu_rects = draw_menu(view, menu_index, ticks, high_score)
        elif state == "SETTINGS":
            settings_rects = draw_settings(view, difficulty, ticks)
        elif state in ("PLAYING", "PAUSED"):
            draw_game(
                view, pos, hunters, elapsed, difficulty, ticks, facing, stamina, high_score
            )
            if state == "PAUSED":
                draw_pause(view, ticks)
        elif state == "GAME_OVER" and hit_age < HIT_DURATION:
            draw_game(
                view, pos, hunters, elapsed, difficulty, ticks, facing, stamina, high_score
            )
            draw_hit_effects(view, particles, hit_age)
        else:
            draw_game_over(view, final_score, final_time, cause, ticks, high_score, new_best)

        scaled = pygame.transform.scale(view, screen.get_size())
        if state == "GAME_OVER" and hit_age < HIT_DURATION:
            shake = 3 * SCALE
            screen.fill((0, 0, 0))
            screen.blit(
                scaled,
                (
                    random.randint(-shake, shake),
                    random.randint(-shake, shake),
                ),
            )
        else:
            screen.blit(scaled, (0, 0))
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
