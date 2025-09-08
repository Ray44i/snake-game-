import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Constants
GRID_HEIGHT, GRID_WIDTH = 20, 20
WINDOW_SIZE = 400
CELL_SIZE = WINDOW_SIZE // GRID_WIDTH
FPS = 8  # Snake speed

# Colors
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GREEN = (0, 200, 0)
RED = (200, 0, 0)

# Window setup
window = pygame.display.set_mode((WINDOW_SIZE, WINDOW_SIZE))
pygame.display.set_caption("Snake")
clock = pygame.time.Clock()
font = pygame.font.SysFont("Arial", 24)

# Snake setup
snake = [
    [GRID_HEIGHT // 2, GRID_WIDTH // 4],
    [GRID_HEIGHT // 2, GRID_WIDTH // 4 - 1],
    [GRID_HEIGHT // 2, GRID_WIDTH // 4 - 2]
]
direction = "RIGHT"
food = [GRID_HEIGHT // 2, GRID_WIDTH // 2]
score = 0


def draw_snake(snake):
    for seg in snake:
        pygame.draw.rect(window, GREEN, (seg[1]*CELL_SIZE, seg[0]*CELL_SIZE, CELL_SIZE, CELL_SIZE))


def draw_food(food):
    pygame.draw.rect(window, RED, (food[1]*CELL_SIZE, food[0]*CELL_SIZE, CELL_SIZE, CELL_SIZE))


def draw_score(score):
    text = font.render(f"Score: {score}", True, WHITE)
    window.blit(text, (10, 10))


def game_over(score):
    window.fill(BLACK)
    msg = font.render(f"Game Over! Final Score: {score}", True, RED)
    window.blit(msg, (WINDOW_SIZE // 6, WINDOW_SIZE // 2))
    pygame.display.update()
    pygame.time.wait(2000)
    pygame.quit()
    sys.exit()


# Game loop
while True:
    # Event handling
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP and direction != "DOWN":
                direction = "UP"
            elif event.key == pygame.K_DOWN and direction != "UP":
                direction = "DOWN"
            elif event.key == pygame.K_LEFT and direction != "RIGHT":
                direction = "LEFT"
            elif event.key == pygame.K_RIGHT and direction != "LEFT":
                direction = "RIGHT"

    # Move snake
    new_head = [snake[0][0], snake[0][1]]
    if direction == "UP": new_head[0] -= 1
    if direction == "DOWN": new_head[0] += 1
    if direction == "LEFT": new_head[1] -= 1
    if direction == "RIGHT": new_head[1] += 1
    snake.insert(0, new_head)

    # Collision check
    if (new_head[0] < 0 or new_head[0] >= GRID_HEIGHT or
        new_head[1] < 0 or new_head[1] >= GRID_WIDTH or
        new_head in snake[1:]):
        game_over(score)

    # Food check
    if new_head == food:
        score += 1
        food = None
    while food is None:
        new_food = [random.randint(0, GRID_HEIGHT - 1), random.randint(0, GRID_WIDTH - 1)]
        if new_food not in snake:
            food = new_food
    else:
        snake.pop()

    # Draw everything
    window.fill(BLACK)
    draw_snake(snake)
    draw_food(food)
    draw_score(score)
    pygame.display.update()
    clock.tick(FPS)
