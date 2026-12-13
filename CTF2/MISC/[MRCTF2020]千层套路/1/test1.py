from PIL import Image
import re, os, math, ast


with open(r"E:\ctf\CTF2\MISC\[MRCTF2020]千层套路\1\qr.txt", 'r') as f:
	data_ = f.readlines()


ans = []
for line in data_:
	line = line.strip().split(',')
	# print(line)
	# break
	if line:
		ans.append((int(line[0][1:]), int(line[1]), int(line[2][:-1])))

# print(ans)

side = int(math.sqrt(len(ans)))
img = Image.new("RGB", (side, side))
img.putdata(ans)
img.save(r"E:\ctf\CTF2\MISC\[MRCTF2020]千层套路\1\1.png")


