import pygame
import random

pygame.init()


class Bat(pygame.sprite.Sprite):
    def __init__(self, player=1):
        super().__init__()

        self.image = pygame.Surface((20, 150))
        self.image.fill("blue" if player == 1 else "red")
        self.rect = self.image.get_rect()
        self.rect.x = 30 if player == 1 else 850
        self.rect.y = 250
        self.player = player
        self.score = 0

    def update(self):
        if self.player==1:
            keys = pygame.key.get_pressed()

            if keys[pygame.K_s]:
                if self.rect.y + 30 <= 450:
                    self.rect.y += 30
            elif keys[pygame.K_z]:
                if self.rect.y - 30 >= 10:
                    self.rect.y -= 30

            

        else:
            keys = pygame.key.get_pressed()

            if keys[pygame.K_l]:
                if self.rect.y + 30 <= 450:
                    self.rect.y += 30
            elif keys[pygame.K_o]:
                if self.rect.y - 30 >= 10:
                    self.rect.y -= 30

    def reset(self):
        self.rect.x = 30  if self.player == 1 else 850
        self.rect.y = 250


class Ball(pygame.sprite.Sprite):
    def __init__(self, player=1):
        super().__init__()

        self.image = pygame.Surface((50, 50))
        self.image.fill("white")
        self.rect = self.image.get_rect()
        self.rect.x = 450 - 20
        self.rect.y = 300 - 20
        self.horizontal_vel = 5#int(random.choice([i for i in range(-8, 8) if i not in [0]]))
        self.vertical_vel = 5#int(random.choice([i for i in range(-8, 8) if i not in [0]]))
        self.can_collide = True
        

    def update(self):
        self.rect.x += self.horizontal_vel
        self.rect.y += self.vertical_vel

        if self.rect.y < 10 or self.rect.y > 540:
            self.vertical_vel *= -1

    def reset(self):
        self.rect.x = 450 - 20
        self.rect.y = 300 - 20
        self.horizontal_vel = 5
        self.vertical_vel = 5
        self.can_collide = True

HEIGHT = 600
WIDTH = 900
screen = pygame.display.set_mode((WIDTH, HEIGHT))
clock = pygame.time.Clock()
running = True
player1 = Bat()
player2 = Bat(2)
ball = Ball()
score_font = pygame.font.Font("pong-score.ttf")

def update_game(screen, player1, player2, ball):
    global score1, score2

    screen.fill("black")

    player1.update()
    player2.update()
    ball.update()

    if ball.rect.colliderect(player1) and ball.can_collide:
        ball.horizontal_vel *= -1
        

    if ball.rect.colliderect(player2) and ball.can_collide:
        ball.horizontal_vel *= -1
        

    if ball.rect.x > 820 or ball.rect.x < 30:
        ball.can_collide = False

    if ball.rect.x > 980:

        player1.score += 1
        ball.reset()
        player1.reset()
        player2.reset()
    
    if ball.rect.x < -80:
        
        player2.score += 1
        ball.reset()
        player1.reset()
        player2.reset()
    
    score1_written = score_font.render(f"{player1.score}", True, (167, 167, 167), True)
    score1_written = pygame.transform.scale(score1_written, (100, 90))
    score1_rect = score1_written.get_rect()
    score1_rect.x = 310
    score1_rect.y = 30

    score2_written = score_font.render(f"{player2.score}", True, (167, 167, 167), True)
    score2_written = pygame.transform.scale(score2_written, (100, 90))
    score2_rect = score1_written.get_rect()
    score2_rect.x = 495
    score2_rect.y = 30


    pygame.draw.rect(screen, (255, 255, 255), (440,0, 20,113))
    pygame.draw.rect(screen, (255, 255, 255), (440,163, 20,113))
    pygame.draw.rect(screen, (255, 255, 255), (440, 326, 20,113))
    pygame.draw.rect(screen, (255, 255, 255), (440,489, 20,113))
    
    
    screen.blit(score1_written, score1_rect)
    screen.blit(score2_written, score2_rect)
    screen.blit(ball.image, ball.rect)
    screen.blit(player1.image, player1.rect)
    screen.blit(player2.image, player2.rect)
    


while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    update_game(screen, player1, player2, ball)


    pygame.display.flip()

    clock.tick(60) 

pygame.quit()