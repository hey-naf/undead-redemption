"""Pixel-art rendering for Undead Redemption.

Everything is drawn at 400x300 and scaled up with nearest-neighbour
so the game keeps a crisp retro look.
"""

import pygame

VIEW_W, VIEW_H = 400, 300

BLACK = (9, 10, 12)
OUTLINE = (18, 20, 20)
BUILDING_A = (52, 56, 52)
BUILDING_B = (43, 47, 45)
WINDOW_DARK = (26, 30, 32)
WINDOW_LIT = (198, 156, 74)
SIDEWALK = (88, 90, 82)
SIDEWALK_LINE = (70, 72, 66)
ROAD = (47, 50, 52)
ROAD_PATCH = (58, 61, 62)
LANE = (152, 146, 104)
FOREGROUND = (26, 30, 28)
GRASS = (38, 52, 38)
CRATE = (112, 78, 46)
CRATE_DARK = (74, 50, 30)
METAL = (186, 190, 186)
GLASS = (66, 92, 96)
LAMP = (224, 190, 104)
MOON = (232, 234, 210)
STAR = (200, 200, 180)
CONE = (198, 112, 48)
BARREL = (96, 104, 96)
PUDDLE = (78, 86, 90)

ACTORS = {
    "zombie": {
        "skin": (126, 178, 106),
        "hair": (48, 58, 42),
        "cloth": (66, 84, 72),
        "pants": (54, 60, 54),
    },
    "knife": {
        "skin": (212, 166, 128),
        "hair": (158, 58, 50),
        "cloth": (110, 62, 58),
        "pants": (64, 58, 54),
    },
    "shovel": {
        "skin": (210, 172, 132),
        "hair": (120, 86, 52),
        "cloth": (122, 108, 62),
        "pants": (70, 64, 52),
    },
    "pitchfork": {
        "skin": (206, 160, 126),
        "hair": (92, 70, 96),
        "cloth": (88, 66, 104),
        "pants": (58, 54, 64),
    },
}


def _rect(surface, color, x, y, w, h):
    pygame.draw.rect(surface, color, (int(x), int(y), int(w), int(h)))


def _stars(seed=(100, 200, 300)):
    """Fixed pseudo-random star positions in the sky."""
    coords = []
    for base in seed:
        for i in range(18):
            x = (base + i * 53) % VIEW_W
            y = (base + i * 31) % 68
            coords.append((x, y))
    return coords


_STARS = _stars()


def draw_world(surface, ticks=0):
    """Draw the night street: buildings, road, sidewalk and foreground."""
    surface.fill(BLACK)

    # Moon and stars.
    pygame.draw.circle(surface, MOON, (346, 34), 14)
    pygame.draw.circle(surface, BLACK, (340, 30), 11)
    for x, y in _STARS:
        if (x + y + ticks) % 11 < 9:
            _rect(surface, STAR, x, y, 1, 1)

    # Rooftop details: fire escapes and small chimneys.
    for i in range(0, VIEW_W, 80):
        _rect(surface, (28, 30, 30), i, 80, 40, 3)
        for x in range(i, i + 38, 6):
            _rect(surface, (28, 30, 30), x, 74, 1, 9)
    for i in range(0, VIEW_W, 120):
        _rect(surface, (38, 40, 40), i + 20, 0, 4, 10)
        _rect(surface, (30, 32, 32), i + 26, 0, 3, 7)

    for i in range(0, VIEW_W, 40):
        block = i // 40
        _rect(surface, BUILDING_A if block % 2 else BUILDING_B, i, 0, 40, 92)
        _rect(surface, OUTLINE, i, 90, 40, 2)
        for wy in (18, 50):
            for wx in (7, 23):
                lit = (block + wx + wy) % 7 == 0
                _rect(surface, WINDOW_LIT if lit else WINDOW_DARK, i + wx, wy, 9, 11)
                pygame.draw.rect(surface, OUTLINE, (i + wx, wy, 9, 11), 1)

    _rect(surface, SIDEWALK, 0, 92, VIEW_W, 18)
    for x in range(0, VIEW_W, 20):
        _rect(surface, SIDEWALK_LINE, x, 92, 1, 18)

    _rect(surface, ROAD, 0, 110, VIEW_W, 100)
    for patch in (
        (18, 126, 12, 2),
        (72, 148, 18, 2),
        (150, 122, 10, 2),
        (214, 182, 22, 2),
        (310, 138, 14, 2),
        (360, 196, 16, 2),
    ):
        _rect(surface, ROAD_PATCH, *patch)
    for x in range(6, VIEW_W, 34):
        _rect(surface, LANE, x, 158, 18, 2)

    draw_puddle(surface, 160, 170)
    draw_barrel(surface, 84, 168)
    draw_cone(surface, 250, 216)

    _rect(surface, SIDEWALK, 0, 210, VIEW_W, 18)
    for x in range(0, VIEW_W, 20):
        _rect(surface, SIDEWALK_LINE, x, 210, 1, 18)

    _rect(surface, FOREGROUND, 0, 228, VIEW_W, VIEW_H - 228)
    for x in range(0, VIEW_W, 16):
        _rect(surface, GRASS, x, 232 + (x // 16) % 2 * 4, 10, 3)

    draw_car(surface, 286, 126)
    draw_crate(surface, 42, 194)
    draw_crate(surface, 344, 212)
    draw_lamp(surface, 130, 92)
    draw_lamp(surface, 320, 92)


def draw_crate(surface, x, y):
    _rect(surface, OUTLINE, x - 1, y - 1, 18, 18)
    _rect(surface, CRATE, x, y, 16, 16)
    _rect(surface, CRATE_DARK, x, y, 16, 2)
    pygame.draw.line(surface, CRATE_DARK, (x, y), (x + 16, y + 16), 2)
    pygame.draw.line(surface, CRATE_DARK, (x + 16, y), (x, y + 16), 2)


def draw_car(surface, x, y):
    _rect(surface, OUTLINE, x - 2, y - 1, 36, 22)
    _rect(surface, (72, 96, 78), x, y, 32, 20)
    _rect(surface, GLASS, x + 6, y + 3, 20, 7)
    _rect(surface, (28, 34, 30), x + 4, y - 1, 7, 3)
    _rect(surface, (28, 34, 30), x + 22, y - 1, 7, 3)
    _rect(surface, LAMP, x + 1, y + 2, 3, 3)
    _rect(surface, (180, 60, 48), x + 29, y + 15, 3, 3)

    # Headlight glow cone.
    glow = pygame.Surface((42, 28), pygame.SRCALPHA)
    pts = [(0, 3), (36, -6), (36, 14)]
    pygame.draw.polygon(glow, (*LAMP, 18), pts)
    surface.blit(glow, (x - 36, y + 2))


def draw_lamp(surface, x, y):
    glow = pygame.Surface((40, 40), pygame.SRCALPHA)
    pygame.draw.circle(glow, (*LAMP, 22), (20, 20), 20)
    pygame.draw.circle(glow, (*LAMP, 8), (20, 20), 28)
    surface.blit(glow, (x - 16, y - 16))
    _rect(surface, OUTLINE, x, y - 16, 2, 18)
    _rect(surface, LAMP, x - 3, y - 18, 8, 4)


def draw_puddle(surface, x, y):
    ellipse = pygame.Surface((34, 14), pygame.SRCALPHA)
    pygame.draw.ellipse(ellipse, (*PUDDLE, 130), (0, 0, 34, 14))
    surface.blit(ellipse, (x, y))


def draw_barrel(surface, x, y):
    _rect(surface, OUTLINE, x - 1, y - 1, 14, 20)
    _rect(surface, BARREL, x, y, 12, 18)
    _rect(surface, (78, 86, 78), x, y + 4, 12, 1)
    _rect(surface, (78, 86, 78), x, y + 12, 12, 1)


def draw_cone(surface, x, y):
    _rect(surface, OUTLINE, x, y + 10, 8, 4)
    _rect(surface, CONE, x + 1, y + 6, 6, 4)
    _rect(surface, CONE, x + 2, y + 2, 4, 4)
    _rect(surface, (248, 232, 92), x + 2, y + 3, 4, 1)


def draw_reach(surface, x, y, reach, color):
    """Faint ring showing how far a hunter's weapon can hit."""
    dark = tuple(channel // 2 for channel in color)
    pygame.draw.circle(surface, dark, (int(x), int(y)), int(reach), 1)


def draw_actor(surface, x, y, kind, facing=1, step=0):
    """Draw a blocky character with a weapon, facing left or right."""
    colors = ACTORS[kind]
    x, y = int(x), int(y)

    # Shadow.
    pygame.draw.ellipse(surface, (16, 18, 18), (x - 8, y + 9, 16, 4))

    lift = 1 if step % 8 < 4 else 0
    # Pants with outline.
    _rect(surface, OUTLINE, x - 5, y + 3 + lift, 4, 6 - lift)
    _rect(surface, OUTLINE, x + 1, y + 4 - lift, 4, 5 + lift)
    _rect(surface, colors["pants"], x - 4, y + 4 + lift, 2, 4)
    _rect(surface, colors["pants"], x + 2, y + 5 - lift, 2, 4)

    # Torso.
    _rect(surface, OUTLINE, x - 5, y - 4, 10, 8)
    _rect(surface, colors["cloth"], x - 4, y - 3, 8, 6)
    if kind == "zombie":
        _rect(surface, (150, 52, 56), x - 2, y - 1, 3, 2)
    _rect(surface, colors["skin"], x - 6, y - 2, 2, 5)
    _rect(surface, colors["skin"], x + 4, y - 2, 2, 5)

    # Head.
    _rect(surface, OUTLINE, x - 4, y - 11, 8, 7)
    _rect(surface, colors["skin"], x - 3, y - 10, 6, 5)
    _rect(surface, colors["hair"], x - 3, y - 10, 6, 2)
    eye_shift = 1 if facing > 0 else -1
    _rect(surface, OUTLINE, x - 1 + eye_shift, y - 7, 1, 1)
    _rect(surface, OUTLINE, x + 1 + eye_shift, y - 7, 1, 1)
    if kind == "zombie":
        _rect(surface, (150, 52, 56), x - 1, y - 5, 2, 1)

    # Weapon.
    if kind == "knife":
        ax = x + (6 if facing > 0 else -6)
        pygame.draw.line(surface, METAL, (ax, y - 1), (ax + facing * 7, y - 4), 2)
    elif kind == "shovel":
        ax = x + (6 if facing > 0 else -6)
        pygame.draw.line(surface, (120, 84, 50), (ax, y), (ax + facing * 9, y - 5), 2)
        _rect(surface, METAL, ax + facing * 9 - 2, y - 7, 4, 3)
    elif kind == "pitchfork":
        ax = x + (6 if facing > 0 else -6)
        pygame.draw.line(surface, (110, 78, 48), (ax, y + 1), (ax + facing * 10, y - 6), 2)
        for offset in (-2, 0, 2):
            pygame.draw.line(
                surface,
                METAL,
                (ax + facing * 10, y - 6 + offset),
                (ax + facing * 13, y - 8 + offset),
                1,
            )
