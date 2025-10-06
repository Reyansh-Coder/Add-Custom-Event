import pygame
import random

# Constants
SCREEN_WIDTH, SCREEN_HEIGHT = 500, 400
MOVEMENT_SPEED = 5
CHANGE_COLOR_EVENT = pygame.USEREVENT + 1  # Custom event for color change

# Initialize Pygame
pygame.init()

# Set up display
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Sprite Color Change Event")

# Load background (optional)
background = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
background.fill(pygame.Color("lightgray"))

# Define Sprite class
class Sprite(pygame.sprite.Sprite):
    def __init__(self, color, width, height):
        super().__init__()
        self.image = pygame.Surface([width, height])
        self.color = color
        self.image.fill(self.color)
        self.rect = self.image.get_rect()

    def move(self, x_change, y_change):
        self.rect.x = max(min(self.rect.x + x_change, SCREEN_WIDTH - self.rect.width), 0)
        self.rect.y = max(min(self.rect.y + y_change, SCREEN_HEIGHT - self.rect.height), 0)

    def change_color(self):
        """Change to a random color"""
        self.color = pygame.Color(random.randint(0,255), random.randint(0,255), random.randint(0,255))
        self.image.fill(self.color)

# Create sprite group and sprites
all_sprites = pygame.sprite.Group()

sprite1 = Sprite(pygame.Color('blue'), 40, 40)
sprite1.rect.topleft = (100, 150)
all_sprites.add(sprite1)

sprite2 = Sprite(pygame.Color('red'), 40, 40)
sprite2.rect.topleft = (300, 150)
all_sprites.add(sprite2)

# Clock
clock = pygame.time.Clock()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == CHANGE_COLOR_EVENT:
            # Change color of both sprites
            for sprite in all_sprites:
                sprite.change_color()
        elif event.type == pygame.KEYDOWN:
            # Press SPACE to trigger custom color change event
            if event.key == pygame.K_SPACE:
                pygame.event.post(pygame.event.Event(CHANGE_COLOR_EVENT))

    # Handle movement for sprite1 with arrow keys
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]:
        sprite1.move(-MOVEMENT_SPEED, 0)
    if keys[pygame.K_RIGHT]:
        sprite1.move(MOVEMENT_SPEED, 0)
    if keys[pygame.K_UP]:
        sprite1.move(0, -MOVEMENT_SPEED)
    if keys[pygame.K_DOWN]:
        sprite1.move(0, MOVEMENT_SPEED)

    # Handle movement for sprite2 with WASD keys
    if keys[pygame.K_a]:
        sprite2.move(-MOVEMENT_SPEED, 0)
    if keys[pygame.K_d]:
        sprite2.move(MOVEMENT_SPEED, 0)
    if keys[pygame.K_w]:
        sprite2.move(0, -MOVEMENT_SPEED)
    if keys[pygame.K_s]:
        sprite2.move(0, MOVEMENT_SPEED)

    # Draw everything
    screen.blit(background, (0, 0))
    all_sprites.draw(screen)
    pygame.display.flip()

    clock.tick(60)

pygame.quit()
