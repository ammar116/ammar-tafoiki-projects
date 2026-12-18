import pygame
import random

# pygame setup
pygame.init()
HIGHT = 1000
WIDTH = 900
screen = pygame.display.set_mode((WIDTH, HIGHT))
clock = pygame.time.Clock()
running = True
score = 0
black, score_font = (0, 0, 0), pygame.font.Font('road-fighter.otf', 100)

class OppCar():
    def __init__(self):
            super().__init__()
            
            self.image = pygame.image.load(random.choice(["opp_car.png", "opp_car1.png", "opp_car2.png"]))
            self.height = 270
            self.width = 100
            self.image = pygame.transform.scale(self.image, (self.width, self.height))
            self.rect = self.image.get_rect()
            self.rect.x = random.choice([150 - self.width//2, 450 - self.width//2, 750 - self.width//2])
            self.rect.y = -self.height - 100
            self.vel = 10

    def update(self):
        
        self.rect.y += self.vel    

    def reset(self):
        self.image = pygame.image.load(random.choice(["opp_car.png", "opp_car1.png", "opp_car2.png"]))
        self.height = 270
        self.width = 100
        self.image = pygame.transform.scale(self.image, (self.width, self.height))
        self.rect = self.image.get_rect()
        self.rect.y = -self.height - 100
        self.rect.x = random.choice([150 - self.width//2, 450 - self.width//2, 750 - self.width//2])

class PlayerCar():
    def __init__(self):
        super().__init__()
        
        self.image = pygame.image.load("car.png")
        self.height = 300
        self.width = 100
        self.image = pygame.transform.scale(self.image, (self.width, self.height))
        self.rect = self.image.get_rect()
        self.possible_lanes = [150 - self.width//2, 450 - self.width//2, 750 - self.width//2]
        self.rect.x = random.choice(self.possible_lanes)
        self.rect.y = 650
        self.cooldown = 0
        self.target = self.rect.x
        
    def update(self):
        
        keys = pygame.key.get_pressed()
        if keys[pygame.K_l] and self.cooldown == 0 and self.rect.x:
            self.rect.x += 300 if self.rect.x + 300 < WIDTH else 0
            self.cooldown = 100
        if keys[pygame.K_k] and self.cooldown == 0:
            self.rect.x -= 300 if self.rect.x - 300 > 0 else 0
            self.cooldown = 100

        self.cooldown -= 10 if self.cooldown else 0


    def reset(self):
        self.rect.y = 650
        self.possible_lanes = [150 - self.width//2, 450 - self.width//2, 750 - self.width//2]
        self.rect.x = random.choice(self.possible_lanes)
        self.target = self.rect.x
car = PlayerCar()
opp_car = OppCar()

def update(screen):
    global score

    screen.fill("gray")
    
    car.update()

    opp_car.update()

    if car.rect.colliderect(opp_car.rect):
        opp_car.reset()
        car.reset()
        score = 0
        opp_car.vel = 10

    if opp_car.rect.y >= HIGHT + opp_car.height:
        score += 1
        opp_car.reset()
        opp_car.vel += 0.5

    score_font_ = score_font.render(f'{score}', True, black, None)
    score_font_rect = score_font_.get_rect()
    
    score_font_rect.x = 400
    score_font_rect.y = 30

    screen.blit(score_font_, score_font_rect)
    screen.blit(car.image, car.rect)    
    screen.blit(opp_car.image, opp_car.rect)

    for x in (290, 590):
        for y in range(10, 880, 196):
            pygame.draw.rect(screen, "white", pygame.Rect(x, y, 10, 180))
                
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    update(screen)
    pygame.display.flip()

    clock.tick(60)  # limits FPS to 60
