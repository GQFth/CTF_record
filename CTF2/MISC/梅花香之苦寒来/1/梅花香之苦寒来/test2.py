from PIL import Image
import math
import ast

with open(r"E:\ctf\CTF2\MISC\梅花香之苦寒来\1\梅花香之苦寒来\2.txt", 'r') as f:
    lines = f.readlines()

ans = []
for line in lines:
    line = line.strip()
    if line:
        ans.append(ast.literal_eval(line))

mx_x = max(p[0] for p in ans)
mx_y = max(p[1] for p in ans)

# side = int(math.sqrt(len(ans)))
img = Image.new("RGB", (mx_x + 1, mx_y + 1), "white")

for x, y in ans:
    img.putpixel((x, y), (0, 0, 0))


img.save(r"E:\ctf\CTF2\MISC\梅花香之苦寒来\1\梅花香之苦寒来\1.png")