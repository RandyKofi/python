import pygame
import random
import math


pygame.init()

WIDTH, HEIGHT = 1400, 820
screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption("Neon SPider Trace")

clock = pygame.time.Clock()

BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (70, 70, 70)
LIGHT = (120, 220, 255)
CYAN = (0, 220, 255)


trail_surface = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
glow_surface = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)

font_big = pygame.font.SysFont("Segoe UI", 34, bold=True)
font_small = pygame.font.SysFont("Segoe UI", 16)

center = (WIDTH // 2, HEIGHT // 2)

dots = []

for x in range(120, WIDTH - 120, 45):
    for y in range(100, HEIGHT - 100, 45):
        jitter_x = random.randint(-8, 8)
        jitter_y = random.randint(-8, 8)
        dots.append((x + jitter_x, y + jitter_y))

nodes = []
radius = 180
for i in range(8):
    angle = math.radians(i * 45)
    x = center[0] + math.cos(angle) * radius
    y = center[1] + math.sin(angle) * radius
    nodes.append((x, y))

particles = []

for i in range(24):
    start = random.choice(nodes)
    target = random.choice(dots)


    particles.append({
        "x": start[0],
        "y": start[1],
        "tx": target[0],
        "ty": target[1],
        "speed": random.uniform(2.2, 4.8),
        "pulse": random.uniform(0, math.pi * 2)
    })

running = True

while running:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    mouse_x, mouse_y = pygame.mouse.get_pos()

    fade = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
    fade.fill((0, 0, 0, 18))
    trail_surface.blit(fade, (0, 0))

    glow_surface.fill((0,0,0,0))
    screen.fill(BLACK)

    for d in dots:
        dist= math.hypot(mouse_x - d[0], mouse_y -d [1])

        glow = max(0, 180 - dist) / 180

        color = (
            int(70 + glow * 120),
            int(70 + glow * 120),
            int(70 + glow * 120)
        )
        
        pygame.draw.circle(screen, color, d, 2)
    for i in range(len(nodes)):
        pygame.draw.line(
            screen,
            (90,90,90),
            center, 
            nodes[i],
            4
        )

    pygame.draw.circle(screen, (140, 140, 140,), center, 10)

    for p in particles:

        dx = p["tx"] - p["x"]
        dy = p["ty"] - p["y"]

        dist = math.hypot(dx,dy)

        if dist < 8:
            p["tx"], p["ty"] = random.choice(dots)

        angle = math.atan2(dy, dx)

        old_x = p["x"]
        old_y = p["y"]

        p["x"] += math.cos(angle) * p["speed"]
        p["y"] += math.sin(angle) * p["speed"]

        pulse = (math.sin(p["pulse"]) + 1) * 0.5
        p["pulse"] += 0.05

        glow_size = int(6 + pulse * 8)

        pygame.draw.line(
            trail_surface,
            (0, 180, 255, 40),
            (old_x, old_y),
            (p["x"], p["y"]),
            2

        )

        for g in range(glow_size, 0, -2):
            alpha = max(5, 25 - g *2)


            pygame.draw.circle(
                glow_surface,
                (0, 220, 255, alpha),
                (int(p["x"]), int(p["y"])),
                g
            )

    screen.blit(trail_surface, (0,0))

    screen.blit(
        glow_surface,
        (0,0),
        special_flags = pygame.BLEND_ADD
    )

    title = font_big.render("RANDY IS GOATED", True, WHITE)
    subtitle = font_small.render(
        "King is this SHII!!!",
        True,
        (140, 140, 140)
    )

    logo = font_small.render(
        "NEXORA",
        True,
        CYAN
    )

    screen.blit(title,(70,60))
    screen.blit(subtitle,(70,105))
    screen.blit(title,(WIDTH - 140,64))

    pygame.display.flip()

pygame.quit()