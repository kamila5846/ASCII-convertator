from PIL import Image 
import os

#алфавит сиволов от светлого к темному тк у меня темная темя если светлая то надо наоборот 
chars = " .:-=+*#%@"

 #ищем картинку 
image_name = ""
for file in os.listdir():
   if file.lower().endswith((".jpg", ".jpeg", ".png", ".bmp")):
      image_name = file
      break

#открывает картинку и делает чб
img = Image.open(image_name).convert("L")

#подгоняем формат под консоль и раземр
width = 80
w, h = img.size
height = int(h / w*width / 2)
img = img.resize ((width, height))

for y in range(height):
    line = ""
    for x in range(width):
        brightness = img.getpixel((x, y))

        index = int(brightness / 256*len(chars))
        line += chars[index]

    print(line)

