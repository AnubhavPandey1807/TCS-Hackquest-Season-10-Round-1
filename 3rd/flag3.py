from PIL import Image

img = Image.open("image_fda169dd22.png")
pixels = img.load()

for x in range(10):
    for y in range(10):
        print(x, y, pixels[x, y])
