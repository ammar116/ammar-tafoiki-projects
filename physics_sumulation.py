# Example file showing a basic pygame "game loop"
import pygame
import numpy

pygame.init()

DISPLAY_WIDTH = 800
DISPLAY_HEIGHT = 600

screen = pygame.display.set_mode((DISPLAY_WIDTH, DISPLAY_HEIGHT))
grid = numpy.zeros([DISPLAY_HEIGHT//10, DISPLAY_WIDTH//10])
clock = pygame.time.Clock()
running = True

while running:
    # poll for events
    # pygame.QUIT event means the user clicked X to close your window
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_s:
                x, y = pygame.mouse.get_pos()
                x = round(x, -1)//10
                y = round(y, -1)//10
                grid[y, x] = 1

            elif event.key == pygame.K_w:
                x, y = pygame.mouse.get_pos()
                x = round(x, -1)//10
                y = round(y, -1)//10
                grid[y, x] = 2

            elif event.key == pygame.K_p:
                x, y = pygame.mouse.get_pos()
                x = round(x, -1)//10
                y = round(y, -1)//10
                grid[y, x] = 3 #platform
            
            elif event.key == pygame.K_g:
                x, y = pygame.mouse.get_pos()
                x = round(x, -1)//10
                y = round(y, -1)//10
                grid[y, x] = 4#gravel
            
            elif event.key == pygame.K_e:
                x, y = pygame.mouse.get_pos()
                x = round(x, -1)//10
                y = round(y, -1)//10
                grid[y, x] = 0
    with pygame.PixelArray(screen) as array:
        for y in range(len(grid) - 1, -1, -1):
            for x in range(len(grid[y]) - 1, -1, -1):
                if grid[y, x] == 1 and y != 59:
                    if grid[y+1, x] == 0:
                        grid[y+1, x] = 1
                        grid[y, x] = 0
                    elif x != 0 and grid[y+1, x-1] == 0:
                        grid[y+1, x-1] = 1
                        grid[y, x] = 0
                    elif x != 79 and grid[y+1, x+1] == 0:
                        grid[y+1, x+1] = 1
                        grid[y, x] = 0
                    
                elif grid[y, x] == 2 and y != 59:
                    #cas 1 
                    if grid[y+1, x] == 0:
                        grid[y+1, x] = 2
                        grid[y, x] = 0
                    
                    elif x != 79 and grid[y+1, x+1] == 0:
                            grid[y+1, x+1] = 2
                            grid[y, x] = 0

                                        
                    elif x != 0 and grid[y+1, x-1] == 0:
                            grid[y+1, x-1] = 2
                            grid[y, x] = 0

                    else: 
                        import random
                        c = random.choice([-1, 1])    
                        if 0 < x < 79 and grid[y, x+c] == 0:
                                grid[y, x+c] = 2
                                grid[y, x] = 0
                        
                elif grid[y, x] == 4 and y != 59:
                    if grid[y+1, x] == 0:
                        grid[y+1, x] = 4
                        grid[y, x] = 0

        with pygame.PixelArray(screen) as array:
            for y in range(len(grid)):
                for x in range(len(grid[y])):
                    if grid[y, x] == 0:
                        array[x*10:(x+1)*10, y*10:(y+1)*10] = (0, 0, 0)
                    elif grid[y, x] == 1:
                        array[x*10:(x+1)*10, y*10:(y+1)*10] = (245, 252, 141)
                                
                    elif grid[y, x] == 2:
                        array[x*10:(x+1)*10, y*10:(y+1)*10] = (92, 211, 255)
                    
                    elif grid[y, x] == 3:
                        array[x*10:(x+1)*10, y*10:(y+1)*10] = (122, 122, 122)

                    elif grid[y, x] == 4:
                        array[x*10:(x+1)*10, y*10:(y+1)*10] = (161, 161, 161)
                        
    pygame.display.flip()

    clock.tick(10)  # limits FPS to 60

pygame.quit()