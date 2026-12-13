from PIL import Image
import re

file_ = r"E:\ctf\CTF2\MISC\梅花香之苦寒来\梅花香之苦寒来\hash.txt"
with open(file_, 'r') as file_hash:
    val = ''.join(file_hash.read().split())

res_1 = r"E:\ctf\CTF2\MISC\梅花香之苦寒来\梅花香之苦寒来\res_1.txt"
with open(res_1, 'w') as se:
    for i in range(0, len(val), 2):
        print(a := chr(int(val[i] + val[i + 1], 16)))
        se.write(a)

with open(res_1, 'r') as f:
    raw = f.read()

coords = re.findall(r'\((\d+),(\d+)\)', raw)
data_ = [(int(a), int(b)) for a, b in coords]
print(data_)

# 计算画布尺寸
W = H = 0
for x, y in data_:
    W = max(W, x); H = max(H, y)
W += 10; H += 10

# '1' 模式为黑白, (W, M) 宽和高的尺寸, 1 (1 为白色)
img = Image.new('1', (W, H), 1)

# 把坐标的点都涂成黑色
for x, y in data_:
    img.putpixel((x, y), 0)

img.save(r"E:\ctf\CTF2\MISC\梅花香之苦寒来\梅花香之苦寒来\res_1.png")