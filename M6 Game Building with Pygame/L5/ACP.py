import random
import sys
import pygame

pygame.init()

SCREEN_WIDTH = 500
SCREEN_HEIGHT = 400
MOVEMENT_SPEED = 5
FONT_SIZE = 36

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Pet Food Collection Game")
clock = pygame.time.Clock()

# TODO 1: Load "pet_bg.jpg" and scale it to (SCREEN_WIDTH, SCREEN_HEIGHT)
loaded_bg = pygame.image.load("pet_bg.jpg")
background_image = pygame.transform.scale(loaded_bg, (SCREEN_WIDTH, SCREEN_HEIGHT))

# TODO 2: Create a named font with pygame.font.SysFont()
font = pygame.font.SysFont("Arial", FONT_SIZE)


class GameSprite(pygame.sprite.Sprite):
    def __init__(self, x, y, width, height, color):
        super().__init__()
        self.image = pygame.Surface((width, height))
        self.image.fill(color)
        self.rect = self.image.get_rect(topleft=(x, y))

    def move(self, x_change, y_change):
        # TODO 3: Keep the sprite inside the screen using min() and max()
        self.rect.x = max(0, min(SCREEN_WIDTH - self.rect.width, self.rect.x + x_change))
        self.rect.y = max(0, min(SCREEN_HEIGHT - self.rect.height, self.rect.y + y_change))


pet = GameSprite(40, SCREEN_HEIGHT // 2 - 20, 40, 40, pygame.Color("saddlebrown"))
pet_food = GameSprite(
    random.randint(220, SCREEN_WIDTH - 50),
    random.randint(30, SCREEN_HEIGHT - 50),
    30,
    30,
    pygame.Color("darkorange"),
)

all_sprites = pygame.sprite.Group()
all_sprites.add(pet, pet_food)

food_collected = False
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    if not food_collected:
        # TODO 4: Read arrow keys and move the pet
        keys = pygame.key.get_pressed()
        x_change = (keys[pygame.K_RIGHT] - keys[pygame.K_LEFT]) * MOVEMENT_SPEED
        y_change = (keys[pygame.K_DOWN] - keys[pygame.K_UP]) * MOVEMENT_SPEED
        pet.move(x_change, y_change)

        # TODO 5: Detect collision, remove food from group, and set food_collected = True
        if pet.rect.colliderect(pet_food.rect):
            all_sprites.remove(pet_food)
            food_collected = True

    screen.blit(background_image, (0, 0))
    all_sprites.draw(screen)

    if food_collected:
        # TODO 6: Render "Food Collected!" in black and center it on screen
        message = font.render("Food Collected!", True, pygame.Color("black"))
        text_x = (SCREEN_WIDTH - message.get_width()) // 2
        text_y = (SCREEN_HEIGHT - message.get_height()) // 2
        screen.blit(message, (text_x, text_y))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
