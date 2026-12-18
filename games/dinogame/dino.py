import pygame
import random

pygame.init()

score = 0
black, score_font = (0, 0, 0), pygame.font.Font('PressStart2P-Regular.ttf', 80)

class Dino(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        self.image = pygame.image.load("dino.png")
        self.image = pygame.transform.scale(self.image, (60, 100))
        self.rect = self.image.get_rect()
        self.rect.x = 30
        self.rect.y = 400 - self.image.get_height()
        self.static_vel = 0
        self.velocity = 0

    def update(self):
        keys = pygame.key.get_pressed()

        if 400 - self.image.get_height() + 10 > self.rect.y > 400 - self.image.get_height() - 10 and keys[pygame.K_SPACE]:
            self.velocity -= 20

        elif self.rect.y < 400 - self.image.get_height():
            self.velocity += 1

        elif 400 - self.image.get_height() + 10 > self.rect.y > 400 - self.image.get_height() - 10:
            self.velocity = 0

        self.rect.y += self.velocity

class Cactus(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        self.image = pygame.image.load(random.choice(["cactus_b.png", "cactus_m.png", "cactus_s.png"]))
        self.rect = self.image.get_rect()
        self.rect.x = 1000
        self.rect.y = 400 - self.image.get_height()
        self.difficulty = 5

    def update(self):
        global score
        if self.rect.x > -100:
            self.rect.x -= self.difficulty
        else:
            self.reset()

            score += 1
            self.difficulty += 0.5

    def reset(self):
        self.image = pygame.image.load(random.choice(["cactus_b.png", "cactus_m.png", "cactus_s.png"]))
        self.rect = self.image.get_rect()
        self.rect.x = 1000
        self.rect.y = 400 - self.image.get_height()
        

HEIGHT = 600
WIDTH = 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
running = True
ground = pygame.image.load("ground.png")
resized_ground = pygame.transform.scale(ground, (800, 200))
dino = Dino()
cactus = Cactus()


def update_game(dino, cactus, screen):
    global score 

    dino.update()
    cactus.update()

    if dino.rect.colliderect(cactus.rect):
        cactus.rect.x = 1000
        dino.rect.y = 400 - dino.image.get_height()
        cactus.difficulty = 5
        score = 0
        
    score_font_ = score_font.render(f'{score}', True, black, None)
    score_font_ = pygame.transform.scale(score_font_, (100, 100))
    score_font_rect = score_font_.get_rect()
    score_font_rect.x = 350
    score_font_rect.y = 30
    
    

    screen.fill("white")

    screen.blit(resized_ground, (0, 400))
    screen.blit(dino.image, dino.rect)
    screen.blit(cactus.image, cactus.rect)
    screen.blit(score_font_, score_font_rect)

    
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    update_game(dino, cactus, screen)

    pygame.display.flip()

    clock.tick(60) 

pygame.quit()