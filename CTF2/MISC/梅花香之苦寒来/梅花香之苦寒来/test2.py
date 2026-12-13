from PIL import Image
import re

file_re = r"E:\ctf\CTF2\MISC\梅花香之苦寒来\梅花香之苦寒来\res.txt"
with open(file_re, 'r') as f:
    raw = f.read()

coords = re.findall(r'\(\s*(\d+)\s*,\s*(\d+)\s*\)', raw)
pts = [(int(a), int(b)) for a, b in coords]

W = max(x for x, y in pts) + 10
H = max(y for x, y in pts) + 10
img = Image.new('1', (W, H), 1)
for x, y in pts:
    img.putpixel((x, y), 0)
img.save(r"E:\ctf\CTF2\MISC\梅花香之苦寒来\梅花香之苦寒来\res.png")