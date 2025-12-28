import pygame
from collections import deque

# Initialize pygame
pygame.init()

WIDTH, HEIGHT = 400, 400
ROWS, COLS = 8, 8
CELL = WIDTH // COLS

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Nearest Path DSA Game")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (0, 200, 0)
RED = (200, 0, 0)
BLUE = (50, 100, 255)
GRAY = (200, 200, 200)

# Grid Map
grid = [
    ['S', '.', '.', '#', '.', '.', '.', '.'],
    ['#', '#', '.', '#', '.', '#', '#', '.'],
    ['.', '.', '.', '.', '.', '.', '#', '.'],
    ['.', '#', '#', '#', '#', '.', '#', '.'],
    ['.', '.', '.', '.', '.', '.', '.', '.'],
    ['.', '#', '#', '#', '#', '#', '.', '#'],
    ['.', '.', '.', '.', '.', '.', '.', 'T'],
    ['#', '#', '.', '#', '#', '.', '#', '#']
]

# Find Start
for r in range(ROWS):
    for c in range(COLS):
        if grid[r][c] == 'S':
            start = (r, c)

# BFS Algorithm
def bfs():
    queue = deque()
    queue.append((start[0], start[1], []))
    visited = set()
    visited.add(start)

    directions = [(-1,0),(1,0),(0,-1),(0,1)]

    while queue:
        x, y, path = queue.popleft()

        if grid[x][y] == 'T':
            return path + [(x, y)]

        for dx, dy in directions:
            nx, ny = x + dx, y + dy
            if 0 <= nx < ROWS and 0 <= ny < COLS:
                if (nx, ny) not in visited and grid[nx][ny] != '#':
                    visited.add((nx, ny))
                    queue.append((nx, ny, path + [(x, y)]))
    return []

path = []

# Draw Grid
def draw():
    screen.fill(WHITE)
    for r in range(ROWS):
        for c in range(COLS):
            rect = pygame.Rect(c*CELL, r*CELL, CELL, CELL)

            if grid[r][c] == '#':
                pygame.draw.rect(screen, BLACK, rect)
            elif grid[r][c] == 'S':
                pygame.draw.rect(screen, GREEN, rect)
            elif grid[r][c] == 'T':
                pygame.draw.rect(screen, RED, rect)
            else:
                pygame.draw.rect(screen, WHITE, rect)

            pygame.draw.rect(screen, GRAY, rect, 1)

    for r, c in path:
        if grid[r][c] == '.':
            pygame.draw.rect(screen, BLUE,
                             (c*CELL, r*CELL, CELL, CELL))

    pygame.display.update()

# Game Loop
running = True
clock = pygame.time.Clock()

while running:
    clock.tick(60)
    draw()

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_SPACE:
                path = bfs()

pygame.quit()
