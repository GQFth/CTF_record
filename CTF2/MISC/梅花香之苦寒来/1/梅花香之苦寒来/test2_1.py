from PIL import Image
import math, ast

with open(r"E:\ctf\CTF2\MISC\梅花香之苦寒来\1\梅花香之苦寒来\2.txt", 'r') as f:
    data_ = f.readlines()

ans = []
for line in data_:
    line = line.strip()
    if line:
        ans.append(ast.literal_eval(line))

mx_x = max(f[0] for f in ans)
mx_y = max(f[1] for f in ans)

img = Image.new("RGB", (mx_x + 1, mx_y + 1), "white")

for x, y in ans:
    img.putpixel((x, y), (0, 0, 0))

img.save(r"E:\ctf\CTF2\MISC\梅花香之苦寒来\1\梅花香之苦寒来\2.png")