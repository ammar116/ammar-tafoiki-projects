import pygame
import random

pygame.init()
screen = pygame.display.set_mode((700, 500))
clock = pygame.time.Clock()
running = True

class Rocks(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load("rock1.png")
        self.image = pygame.transform.scale(self.image, (scale:=random.randint(100, 200), scale))
        self.rect = self.image.get_rect()
        self.rect.x = random.randint(1, 640)
        self.rect.y = -190
        self.gravity = scale / 10
    def update(self):
        if self.rect.y >= 700:

            self.reset_pos()

        else:
            self.rect.y += self.gravity 

    def reset_pos(self):
        self.image = pygame.image.load("rock1.png")
        self.image = pygame.transform.scale(self.image, (scale:=random.randint(150, 200), scale))
        self.rect = self.image.get_rect()
        self.gravity = scale / 10

        self.rect.y = -190
        self.rect.x = random.choice(range(1, 640, 30))

class Player(pygame.sprite.Sprite):
    def __init__(self) -> None:
        super().__init__()
        self.still_image = pygame.image.load("playa.png")
        self.still_image = pygame.transform.scale(self.still_image, (50, 115))
        self.still_rect = self.still_image.get_rect()
        self.still_rect.x = 300
        self.still_rect.y = 370

        self.running_left_image = pygame.image.load("playa_running_left.png")
        self.running_left_image = pygame.transform.scale(self.running_left_image, (100, 115))
        self.running_left_rect = self.running_left_image.get_rect()
        self.running_left_rect.x = 300
        self.running_left_rect.y = 370

        self.running_right_image = pygame.image.load("playa_running_right.png")
        self.running_right_image = pygame.transform.scale(self.running_right_image, (100, 115))
        self.running_right_rect = self.running_right_image.get_rect()
        self.running_right_rect.x = 300
        self.running_right_rect.y = 370

        self.state = "still"

    def update(self):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_q]:
            self.state = "running left"
            self.running_left_rect.x -= 10
            self.running_right_rect.x -= 10
            self.still_rect.x -= 10


        elif keys[pygame.K_d]:
            self.state = "running right"
            self.running_left_rect.x += 10
            self.running_right_rect.x += 10
            self.still_rect.x += 10


        else:
            self.state = "still"

background = pygame.image.load("bg_cliff.png")
background = pygame.transform.scale(background, (700, 500))
background_rect = background.get_rect()

player = Player()

rock = Rocks()

#spider = Spider()

def collided(playa, rock):
    if playa.still_rect.colliderect(rock.rect):
        playa.still_rect.x = 300
        playa.running_right_rect.x = 300
        playa.running_left_rect.x = 300
        playa.jumping_rect.x = 300
        rock.reset_pos()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.blit(background, background_rect)

    player.update()
    
    rock.update()

    collided(player, rock)


    if player.state == 'still':
        screen.blit(player.still_image, player.still_rect)

    elif player.state == "running left":
        screen.blit(player.running_left_image, player.running_left_rect)

    elif player.state == "running right":
        screen.blit(player.running_right_image, player.running_right_rect)

    elif player.state == 'jumping':
        screen.blit(player.jumping_image, player.jumping_rect)

    screen.blit(rock.image, rock.rect)



    pygame.display.flip()

    clock.tick(60)

pygame.quit()
