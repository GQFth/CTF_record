print(hex(ord('P')), hex(ord('K')))

nums = [0x33, 0x32, 0x6c, 0x5A, 0x33, 0x30, 0x3D]
for c in nums:
    print(chr(c), end = '')
print("")

from PIL import Image
img = Image.open(r"E:\ctf\CTF2\MISC\[湖南省赛2019]Findme\Findme\4.png")
print(img.info)