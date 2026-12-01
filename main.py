"""Undead Redemption - a 2D top-down survival game.

Current slice: a window with a keyboard-controlled zombie.
Hunters, weapons and scoring come in later commits.
"""

import pygame

WIDTH, HEIGHT = 800, 600
FPS = 60
PLAYER_SPEED = 220  # pixels per second
PLAYER_RADIUS = 14

BACKGROUND = (37, 51, 40)
PLAYER_COLOR = (150, 214, 128)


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


def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Undead Redemption")
    clock = pygame.time.Clock()

    pos = pygame.Vector2(WIDTH / 2, HEIGHT / 2)
    running = True

    while running:
        dt = clock.tick(FPS) / 1000.0

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                running = False

        move_player(pos, pygame.key.get_pressed(), dt)

        screen.fill(BACKGROUND)
        pygame.draw.circle(
            screen, PLAYER_COLOR, (round(pos.x), round(pos.y)), PLAYER_RADIUS
        )
        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
