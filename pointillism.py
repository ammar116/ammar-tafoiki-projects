from PIL import Image
import numpy
import tkinter as tk


image = Image.open("test").convert("RGB")
pixel_array = numpy.array(image)
image_width, image_height = image.size
image_width, image_height = (image_width // 10) * 10, (image_height // 10) * 10
chunk_array = []
for y in range(0, image_height, 10):
    row = []
    for x in range(0, image_width, 10):
        area_pixels = pixel_array[y:y+10, x:x+10]
        r, g, b = numpy.mean(area_pixels, axis=(0, 1))
        col = [r, g, b]

        row.append(col)

    chunk_array.append(row)



root = tk.Tk()
canvas = tk.Canvas(root, width=image_width, height=image_height, highlightthickness=0)
canvas.pack()


def draw_custom_circle(canvas, x, y, color):
    x1, y1 = x, y
    x2, y2 = x+10, y+10
    return canvas.create_oval(x1, y1, x2, y2, fill=color, outline=color)


for y in range(len(chunk_array)):
    for x in range(len(chunk_array[0])):
        color = hex_color = f"#{int(chunk_array[y][x][0]):02x}{int(chunk_array[y][x][1]):02x}{int(chunk_array[y][x][2]):02x}"
        draw_custom_circle(canvas, x*10, y*10, color)

#root.geometry(f"{image_width}x{image_height}")
root.mainloop()