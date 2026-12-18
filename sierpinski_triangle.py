import tkinter
import random

SCREEN_WIDTH = 700
screen = tkinter.Tk()
screen.geometry(f"{SCREEN_WIDTH}x{SCREEN_WIDTH}")
screen.configure(bg="white")
canvas = tkinter.Canvas(screen, width=SCREEN_WIDTH, height=SCREEN_WIDTH, highlightthickness=0)
canvas.pack()

x1 = SCREEN_WIDTH // 2
y1 = 0
x2 = 0
y2 = SCREEN_WIDTH 
x3 = SCREEN_WIDTH 
y3 = SCREEN_WIDTH

angle1 = (x1, y1)
angle2 = (x2, y2)
angle3 = (x3, y3)

canvas.create_polygon((*angle1, *angle2, *angle3), fill="white", outline="black")



rx = random.randint(0, SCREEN_WIDTH)    
ry = random.randint(0, SCREEN_WIDTH)


for i in range(1000):

    r_angle = random.choice([angle1, angle2, angle3])
    ax = r_angle[0]
    ay = r_angle[1]
    mx = (rx + ax) / 2
    my = (ry + ay) / 2
    
    canvas.create_line(rx, ry, mx, my)

    rx = mx
    ry = my

screen.mainloop()