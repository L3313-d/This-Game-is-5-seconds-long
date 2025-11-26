import pygame
pygame.init()

SCREEN_WIDTH = 640
SCREEN_HEIGHT = 480
TILE_SIZE = 32

screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
clock = pygame.time.Clock()

# -------------------------
# PLAYER
# -------------------------
class Player(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((32, 32))
        self.image.fill((255, 0, 0))
        self.rect = self.image.get_rect()
        self.rect.x = 100
        self.rect.y = 230

        self.vel_y = 0

    def update(self, tiles):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_RIGHT]:
            self.rect.x += 4

        if keys[pygame.K_SPACE] and self.vel_y == 0:
            self.vel_y = -15

        self.vel_y += 1
        self.rect.y += self.vel_y

        for t in tiles:
            if self.rect.colliderect(t):
                if self.vel_y > 0:
                    self.rect.bottom = t.top
                    self.vel_y = 0


# -------------------------
# LEVEL: ONLY 3 BLOCKS
# -------------------------
level_data = [
    "                                ",
    "                                ",
    "                                ",
    "                                ",
    "                                ",
    "                                ",
    "                                ",
    "                                ",
    "                                ",
    "                                ",
    "                                ",
    "                                ",
    "                                ",
    "                                ",
    "                                ",
    "                                ",
    "                                ",
    "                                ",
    "GGG                             ", 
]

tiles = []
for y, row in enumerate(level_data):
    for x, char in enumerate(row):
        if char == "G":
            tiles.append(pygame.Rect(x * TILE_SIZE, y * TILE_SIZE, TILE_SIZE, TILE_SIZE))

player = Player()

# -------------------------
# GAME STATES
# -------------------------
PLAYING = 0
SHOW_MADE_BY = 1
state = PLAYING
timer = 0

# -------------------------
# MAIN LOOP
# -------------------------
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # -------------------------
    # PLAYING STATE
    # -------------------------
    if state == PLAYING:
        player.update(tiles)

        # Mario fell off the platform
        if player.rect.y > SCREEN_HEIGHT:
            state = SHOW_MADE_BY
            timer = pygame.time.get_ticks()  # start timer

    # -------------------------
    # DRAW
    # -------------------------

    if state == PLAYING:
        screen.fill((100, 149, 237))

        for t in tiles:
            pygame.draw.rect(screen, (0, 255, 0), t)

        screen.blit(player.image, player.rect)

    # -------------------------
    # BLACK SCREEN WITH TEXT
    # -------------------------
    elif state == SHOW_MADE_BY:
        screen.fill((0, 0, 0))

        font = pygame.font.SysFont(None, 40)
        text = font.render("MADE BY Jacob Rivenburgh", True, (255, 255, 255))
        screen.blit(text, (SCREEN_WIDTH//2 - 200, SCREEN_HEIGHT//2 - 32))

        # After 3 seconds, close game
        if pygame.time.get_ticks() - timer > 3000:
            running = False

    pygame.display.flip()
    clock.tick(60)

pygame.quit()