from PIL import Image
import ast, math

with open(r"E:\ctf\CTF2\MISC\[MRCTF2020]千层套路\qr.txt", 'r') as f:
	data_ = f.readlines()

ans = []
for line in data_:
	line = line.strip()
	if line:
		ans.append(ast.literal_eval(line))

side = int(math.isqrt(len(ans)))
img = Image.new("RGB", (side, side))
img.putdata(ans)
img.save(r"E:\ctf\CTF2\MISC\[MRCTF2020]千层套路\test4.png")