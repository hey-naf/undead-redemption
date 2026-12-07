"""Undead Redemption - a 2D top-down survival game.

Current slice: the zombie can move, and hunters with different weapons chase it.
Collision, scoring and game over come in later commits.
"""

from dataclasses import dataclass

import pygame

WIDTH, HEIGHT = 800, 600
FPS = 60
PLAYER_SPEED = 220  # pixels per second
PLAYER_RADIUS = 14

BACKGROUND = (37, 51, 40)
PLAYER_COLOR = (150, 214, 128)
WEAPON_COLOR = (232, 232, 210)


@dataclass
class Hunter:
    pos: pygame.Vector2
    speed: float  # pixels per second
    reach: float  # weapon reach in pixels
    weapon: str
    color: tuple[int, int, int]


def create_hunters():
    """Return the starting mob: a quick knife, a shovel and a long pitchfork."""
    return [
        Hunter(pygame.Vector2(100, 100), 145, 26, "knife", (226, 122, 94)),
        Hunter(pygame.Vector2(700, 120), 110, 38, "shovel", (224, 194, 108)),
        Hunter(pygame.Vector2(400, 500), 80, 58, "pitchfork", (202, 116, 182)),
    ]


def move_player(pos, pressed, dt):
    """Move the zombie from held keys, keeping it inside the window."""
    dx = int(pressed[pygame.K_RIGHT] or pressed[pygame.K_d]) - int(
        pressed[pygame.K_LEFT] or pressed[pygame.K_a]
    )
    dy = int(pressed[pygame.K_DOWN] or pressed[pygame.K_s]) - int(
        pressed[pygame.K_UP] or pressed[pygame.K_w]
    )

    if dx or dy:
        direction = pygame.Vector2(dx, dy).normalize()
        pos += direction * PLAYER_SPEED * dt

    pos.x = max(PLAYER_RADIUS, min(pos.x, WIDTH - PLAYER_RADIUS))
    pos.y = max(PLAYER_RADIUS, min(pos.y, HEIGHT - PLAYER_RADIUS))


def move_hunters(hunters, player_pos, dt):
    """Chase the zombie, stopping once a hunter is in weapon range."""
    for hunter in hunters:
        direction = player_pos - hunter.pos
        distance = direction.length()
        if distance > hunter.reach:
            step = min(hunter.speed * dt, distance - hunter.reach)
            hunter.pos += direction.normalize() * step


def draw_hunters(screen, hunters, player_pos):
    """Draw each hunter, its weapon, and a faint circle showing its reach."""
    for hunter in hunters:
        position = (round(hunter.pos.x), round(hunter.pos.y))
        dark = tuple(channel // 2 for channel in hunter.color)
        pygame.draw.circle(screen, dark, position, hunter.reach, 1)
        pygame.draw.circle(screen, hunter.color, position, 11)

        direction = player_pos - hunter.pos
        if direction.length_squared() > 0:
            tip = hunter.pos + direction.normalize() * min(hunter.reach, 34)
            pygame.draw.line(
                screen, WEAPON_COLOR, position, (round(tip.x), round(tip.y)), 3
            )


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Undead Redemption")
    clock = pygame.time.Clock()

    pos = pygame.Vector2(WIDTH / 2, HEIGHT / 2)
    hunters = create_hunters()
    running = True

    while running:
        dt = clock.tick(FPS) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False

        move_player(pos, pygame.key.get_pressed(), dt)
        move_hunters(hunters, pos, dt)

        screen.fill(BACKGROUND)
        draw_hunters(screen, hunters, pos)
        pygame.draw.circle(
            screen, PLAYER_COLOR, (round(pos.x), round(pos.y)), PLAYER_RADIUS
        )
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
