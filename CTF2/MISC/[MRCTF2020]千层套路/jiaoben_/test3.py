from PIL import Image
import ast
import math

with open(r"E:\ctf\CTF2\MISC\[MRCTF2020]千层套路\qr.txt", 'r') as f:
    data_ = f.readlines()

pixels = []
for line in data_:
    line = line.strip()
    if line:
        pixels.append(ast.literal_eval(line))

    
side = int(math.isqrt(len(pixels)))
img = Image.new("RGB", (side, side))
img.putdata(pixels)
img.save(r"E:\ctf\CTF2\MISC\[MRCTF2020]千层套路\test3.png")