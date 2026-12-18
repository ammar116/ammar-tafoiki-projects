import pygame

class X(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load('x.png')
        self.image = pygame.transform.scale(self.image, (140, 140))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.type = "x"

class O(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.image.load('oo.png')
        self.image = pygame.transform.scale(self.image, (140, 140))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.type = "o"

pygame.init()
screen = pygame.display.set_mode((600, 600))
clock = pygame.time.Clock()
running = True
grid = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
rounds = ["x", "o"]
clicks = 0
scorex = 0
scoreo = 0
round = "x"

def update_game(screen):
    global clicks, round, rounds, scoreo, scorex, grid

    screen.fill("black") 

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()

        elif event.type == pygame.MOUSEBUTTONUP:
            ix, iy = event.pos 
            clicks += 1
            
    #clicking
    try:
        rx, ry = int(ix//200), int(iy//200)
        if grid[rx][ry] == 0:
            grid[rx][ry] = X((rx*200)+30, (ry*200)+30) if round == "x" else O((rx*200)+30, (ry*200)+30)
            round = rounds[clicks%2]

        
    except:
        ...    

    #win check horizontal
    for y_range in grid:
        if 0 not in y_range:
            if len(set([cell.type for cell in y_range])) == 1:
                if y_range[0].type == "x":
            
                    scorex += 1
                    
                    grid = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
                    print(f"X:{scorex} O:{scoreo}")
        
                elif y_range[0].type == "o":
                    scoreo += 1
                    grid = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
                    print(f"X:{scorex} O:{scoreo}")

    #win check diagonal
    if 0 not in [grid[0][0], grid[1][1], grid[2][2]]:
        if len(set([grid[0][0].type, grid[1][1].type, grid[2][2].type])) == 1:
            if grid[0][0].type == "x":
                scorex +=1
                grid = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
                print(f"X:{scorex} O:{scoreo}")
            if grid[0][0].type == "o":
                scoreo +=1
                grid = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
                print(f"X:{scorex} O:{scoreo}")
    if 0 not in [grid[0][2], grid[1][1], grid[2][0]]:
        if len(set([grid[0][2].type, grid[1][1].type, grid[2][0].type])) == 1:
            if grid[0][2].type == "x":
                scorex +=1
                grid = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
                print(f"X:{scorex} O:{scoreo}")
            if grid[0][2].type == "o":
                scoreo +=1
                grid = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
                print(f"X:{scorex} O:{scoreo}")
    
    #win check vertical
    for x in range(len(grid[0])):
            if 0 not in [grid[0][x], grid[1][x],  grid[2][x]]:
                
                if grid[0][x].type == grid[1][x].type == grid[2][x].type:
                    if grid[0][x].type == "x":
                        scorex +=1
                        grid = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
                        print(f"X:{scorex} O:{scoreo}")
                    if grid[0][x].type == "o":
                        scoreo +=1
                        grid = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]
                        print(f"X:{scorex} O:{scoreo}")
    
    #rendring
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            if grid[y][x]:
                screen.blit(grid[y][x].image, grid[y][x].rect)
                

    
    
    pygame.draw.rect(screen, (255, 255, 255), (190, 30, 20, 540))
    pygame.draw.rect(screen, (255, 255, 255), (390, 30, 20, 540))
    pygame.draw.rect(screen, (255, 255, 255), (30, 190, 540, 20))
    pygame.draw.rect(screen, (255, 255, 255), (30, 390, 540, 20))

while running:
    

    
    update_game(screen)


    pygame.display.flip()

    clock.tick(60)

pygame.quit()