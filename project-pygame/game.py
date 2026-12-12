import pygame
import random
import sys

pygame.init()

# Screen settings
WIDTH = 500
HEIGHT = 700

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("HIGHWAY CHALLENGE")

clock = pygame.time.Clock()

# Colours
GREEN = (20, 130, 50)
DARK = (35, 35, 35)
WHITE = (255, 255, 255)
RED = (255, 40, 40)
BLUE = (30, 130, 255)
YELLOW = (255, 220, 0)
BLACK = (0, 0, 0)

font = pygame.font.SysFont("Arial", 28, bold=True)
big_font = pygame.font.SysFont("Arial", 48, bold=True)

# Road
ROAD_LEFT = 70
ROAD_RIGHT = 430

# Player car
player = pygame.Rect(220, 560, 55, 95)

# Enemy cars
enemies = []

for i in range(3):
    enemies.append(
        pygame.Rect(
            random.choice([100, 220, 340]),
            -150 - i * 220,
            55, 95
        )
    )

# Game variables
score = 0
speed = 6
game_over = False
road_line_y = 0

def draw_car(rect, color):
    pygame.draw.rect(screen, color, rect, border_radius=10)

    # Windows
    pygame.draw.rect(
        screen, (180, 230, 255),
        (rect.x + 10, rect.y + 12, 35, 22),
        border_radius=5
    )

    pygame.draw.rect(
        screen, (180, 230, 255),
        (rect.x + 10, rect.y + 60, 35, 18),
        border_radius=5
    )

    # Wheels
    pygame.draw.rect(
        screen, BLACK,
        (rect.x - 5, rect.y + 15, 7, 22)
    )

    pygame.draw.rect(
        screen, BLACK,
        (rect.right - 2, rect.y + 15, 7, 22)
    )

    pygame.draw.rect(
        screen, BLACK,
        (rect.x - 5, rect.y + 65, 7, 22)
    )

    pygame.draw.rect(
        screen, BLACK,
        (rect.right - 2, rect.y + 65, 7, 22)
    )

def reset_game():
    global score, speed, game_over, road_line_y

    score = 0
    speed = 6
    game_over = False
    road_line_y = 0

    player.x = 220
    player.y = 560

    for i, enemy in enumerate(enemies):
        enemy.x = random.choice([100, 220, 340])
        enemy.y = -150 - i * 220

running = True

while running:

    clock.tick(60)

    for event in pygame.event.get():

        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r and game_over:
                reset_game()

    keys = pygame.key.get_pressed()

    # Background
    screen.fill(GREEN)

    # Highway
    pygame.draw.rect(
        screen, DARK,
        (ROAD_LEFT, 0, ROAD_RIGHT - ROAD_LEFT, HEIGHT)
    )

    # Road borders
    pygame.draw.rect(screen, WHITE, (ROAD_LEFT, 0, 5, HEIGHT))
    pygame.draw.rect(screen, WHITE, (ROAD_RIGHT - 5, 0, 5, HEIGHT))

    if not game_over:

        # Road moving lines
        road_line_y += speed

        if road_line_y >= 80:
            road_line_y = 0

        for y in range(-80, HEIGHT, 160):
            pygame.draw.rect(
                screen, YELLOW,
                (245, y + road_line_y, 10, 80)
            )

        # Player movement
        if keys[pygame.K_LEFT]:
            player.x -= 6

        if keys[pygame.K_RIGHT]:
            player.x += 6

        if keys[pygame.K_UP]:
            player.y -= 5

        if keys[pygame.K_DOWN]:
            player.y += 5

        # Keep player on road
        player.x = max(ROAD_LEFT + 10, min(ROAD_RIGHT - 65, player.x))
        player.y = max(10, min(HEIGHT - 105, player.y))

        # Enemy movement
        for enemy in enemies:

            enemy.y += speed

            if enemy.y > HEIGHT:
                enemy.y = -120
                enemy.x = random.choice([100, 220, 340])
                score += 10

            # Collision
            if player.colliderect(enemy):
                game_over = True

            draw_car(enemy, RED)

        # Player car
        draw_car(player, BLUE)

        # Increase difficulty
        speed = 6 + score // 100

        # Score
        score_text = font.render(
            "SCORE: " + str(score), True, WHITE
        )

        level_text = font.render(
            "LEVEL: " + str(score // 100 + 1), True, YELLOW
        )

        screen.blit(score_text, (15, 15))
        screen.blit(level_text, (350, 15))

    else:

        # Game over
        over_text = big_font.render(
            "GAME OVER", True, RED
        )

        final_text = font.render(
            "FINAL SCORE: " + str(score),
            True, WHITE
        )

        restart_text = font.render(
            "PRESS R TO RESTART",
            True, YELLOW
        )

        screen.blit(over_text, (85, 250))
        screen.blit(final_text, (130, 330))
        screen.blit(restart_text, (105, 400))

    pygame.display.update()

pygame.quit()
sys.exit()