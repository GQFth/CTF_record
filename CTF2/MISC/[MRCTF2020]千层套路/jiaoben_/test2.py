from PIL import Image
import math
import ast

with open(r"E:\ctf\CTF2\MISC\[MRCTF2020]千层套路\qr.txt", 'r') as f:
    lines = f.readlines()

pixels = []
for line in lines:
    line = line.strip()
    if line:
        pixels.append(ast.literal_eval(line))

side = int(math.sqrt(len(pixels)))
img = Image.new("RGB", (side, side))
img.putdata(pixels)
img.save(r"E:\ctf\CTF2\MISC\[MRCTF2020]千层套路\qr.png")
