import pygame
import random

# Initialize Pygame
pygame.init()

# Game screen settings
screen_width = 800
screen_height = 600
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("Gun Game")

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)
GREEN = (0, 255, 0)

# Player settings
player_width = 50
player_height = 50
player_x = screen_width // 2 - player_width // 2
player_y = screen_height - player_height - 10
player_speed = 5

# Bullet settings
bullet_width = 5
bullet_height = 10
bullet_speed = 7
bullets = []

# Enemy settings
enemy_width = 50
enemy_height = 50
enemy_speed = 3
enemies = []

# Game clock
clock = pygame.time.Clock()

# Fonts
font = pygame.font.SysFont('Arial', 20)

# Game loop flag
running = True

# Function to draw player
def draw_player(x, y):
    pygame.draw.rect(screen, GREEN, (x, y, player_width, player_height))

# Function to draw bullets
def draw_bullet(bullet):
    pygame.draw.rect(screen, WHITE, bullet)

# Function to draw enemies
def draw_enemy(enemy):
    pygame.draw.rect(screen, RED, enemy)

# Function to handle bullet movement
def move_bullets():
    global bullets
    for bullet in bullets:
        bullet.y -= bullet_speed
        if bullet.y < 0:
            bullets.remove(bullet)

# Function to handle enemy movement
def move_enemies():
    global enemies
    for enemy in enemies:
        enemy.y += enemy_speed
        if enemy.y > screen_height:
            enemies.remove(enemy)

# Function to detect collision between bullet and enemy
def check_collisions():
    global bullets, enemies
    for bullet in bullets:
        for enemy in enemies:
            if bullet.colliderect(enemy):
                bullets.remove(bullet)
                enemies.remove(enemy)
                break

# Function to spawn new enemies
def spawn_enemy():
    enemy_x = random.randint(0, screen_width - enemy_width)
    enemy_y = -enemy_height
    enemy = pygame.Rect(enemy_x, enemy_y, enemy_width, enemy_height)
    enemies.append(enemy)

# Main game loop
while running:
    screen.fill(BLACK)  # Clear the screen
    
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Player movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and player_x > 0:
        player_x -= player_speed
    if keys[pygame.K_RIGHT] and player_x < screen_width - player_width:
        player_x += player_speed
    if keys[pygame.K_UP] and player_y > 0:
        player_y -= player_speed
    if keys[pygame.K_DOWN] and player_y < screen_height - player_height:
        player_y += player_speed

    # Shooting mechanic
    if keys[pygame.K_SPACE]:
        bullet = pygame.Rect(player_x + player_width // 2 - bullet_width // 2, player_y, bullet_width, bullet_height)
        bullets.append(bullet)

    # Move bullets and enemies
    move_bullets()
    move_enemies()

    # Check for collisions
    check_collisions()

    # Draw everything
    draw_player(player_x, player_y)
    for bullet in bullets:
        draw_bullet(bullet)
    for enemy in enemies:
        draw_enemy(enemy)

    # Spawn enemies at random intervals
    if random.randint(1, 100) <= 2:  # 2% chance to spawn an enemy each frame
        spawn_enemy()

    # Update the screen
    pygame.display.update()

    # Frame rate
    clock.tick(60)

# Quit the game
pygame.quit()
