import pygame
import random

pygame.init()

score = 0
black, score_font = (255, 255, 255), pygame.font.Font("PressStart2P-Regular.ttf")

class SnakeCell(pygame.sprite.Sprite):
    def __init__(self, x=round(random.randint(0, 600)//10, 0), y=round(random.randint(0, 600)//10, 0)):
        super().__init__()

        self.image = pygame.image.load('snakecell.jpg')
        self.image = pygame.transform.scale(self.image, (20, 20))
        
        self.rect = self.image.get_rect()
        self.rect.y = y
        self.rect.x = x
        

class Apple(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()

        self.image = pygame.image.load('apple.png')
        self.image = pygame.transform.scale(self.image, (30, 30))
        
        self.rect = self.image.get_rect()
        self.rect.y = random.randint(0, 570)
        self.rect.x = random.randint(0, 570)
        
            
    def reset(self):
        self.rect.y = random.randint(0, 570)
        self.rect.x = random.randint(0, 570)
        

direction = "still"


def update_game(snake_list, apple):
    global direction, score

    screen.fill("black")
    keys = pygame.key.get_pressed()
    #key direction
    if keys[pygame.K_UP]:
        direction = "up"
    elif keys[pygame.K_DOWN]:
        direction = "down"
    elif keys[pygame.K_RIGHT]:
        direction = "right"
    elif keys[pygame.K_LEFT]:
        direction = "left"

    snake_list[0].direction = direction
    #movement
    if direction == 'up':
        new_cell = SnakeCell()
        new_cell.rect.x = snake_list[0].rect.x
        new_cell.rect.y = snake_list[0].rect.y - 10

        snake_list.insert(0, new_cell)
        snake_list.pop()

    elif direction == 'down':
        new_cell = SnakeCell()
        new_cell.rect.x = snake_list[0].rect.x
        new_cell.rect.y = snake_list[0].rect.y + 10

        snake_list.insert(0, new_cell)
        snake_list.pop()
        
    elif direction == 'right':
        new_cell = SnakeCell()
        new_cell.rect.x = snake_list[0].rect.x + 10
        new_cell.rect.y = snake_list[0].rect.y

        snake_list.insert(0, new_cell)
        snake_list.pop()
        
    elif direction == 'left':
        new_cell = SnakeCell()
        new_cell.rect.x = snake_list[0].rect.x - 10
        new_cell.rect.y = snake_list[0].rect.y 

        snake_list.insert(0, new_cell)
        snake_list.pop()
        
    #out of screen handling
    if snake_list[0].rect.x > 600: #+ len(snake_list) * 10 :
        snake_list[0].rect.x -= 600 #+ len(snake_list) * 10 

    elif snake_list[0].rect.x < 0: #- len(snake_list) * 10 :
        snake_list[0].rect.x += 600# + len(snake_list) * 10

    if snake_list[0].rect.y > 600: #+ len(snake_list) * 10 :
        snake_list[0].rect.y -= 600 #+ len(snake_list) * 10 

    if snake_list[0].rect.y < 0:# - len(snake_list) * 10 :
        snake_list[0].rect.y += 600 #+ len(snake_list) * 10

   
    #score mechanics
    if snake_list[0].rect.colliderect(apple.rect):
        apple.reset()
        snake_list.append(SnakeCell(y=snake_list[-1].rect.y, x=snake_list[-1].rect.x))
        score += 1

    score_in_font = score_font.render(f"{score}", True, black, None)
    score_rect = score_in_font.get_rect()
    score_rect.x = 300
    score_rect.y = 40

    screen.blit(score_in_font, score_rect)
    for i in snake_list:
        screen.blit(i.image, i.rect)
    
    screen.blit(apple.image, apple.rect)


    pygame.display.flip()


HEIGHT = 600
WIDTH = 600
screen = pygame.display.set_mode((HEIGHT, WIDTH))
clock = pygame.time.Clock()
running = True
snake = [SnakeCell()]
apple = Apple()

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    update_game(snake, apple)
    

    clock.tick(10) 
pygame.quit()