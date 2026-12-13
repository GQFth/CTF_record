from PIL import Image
from Crypto.Util.number import *
from random import shuffle, randint, getrandbits

# 加载图片
flagImg = Image.open('flag.png')
# 计算当前图片的 宽 和 高
width = flagImg.width
height = flagImg.height

# 绘制图像
def makeSourceImg():
    # 计算出一个超大的随机数 ( width * height * 24 )
    colors = long_to_bytes(getrandbits(width * height * 24))[::-1]
    # 创建画布大小尺寸
    img = Image.new('RGB', (width, height))
    x = 0
    # 我们逐个坐标枚举
    for i in range(height):
        for j in range(width):
            # 以每段三字节即 (R, G, B) 绘制图像
            img.putpixel((j, i), (colors[x], colors[x + 1], colors[x + 2]))
            x += 3
    return img


def xorImg(keyImg, sourceImg):
    img = Image.new('RGB', (width, height))
    for i in range(height):
        for j in range(width):
            p1, p2 = keyImg.getpixel((j, i)), sourceImg.getpixel((j, i))
            img.putpixel((j, i), tuple([(p1[k] ^ p2[k]) for k in range(3)]))
    return img

"""
source文件夹下面的图片生成过程：
def makeImg():
    colors = list(long_to_bytes(getrandbits(width * height * 23)).zfill(width * height * 24))
    shuffle(colors)
    colors = bytes(colors)
    img = Image.new('RGB', (width, height))
    x = 0
    for i in range(height):
        for j in range(width):
            img.putpixel((j, i), (colors[x], colors[x + 1], colors[x + 2]))
            x += 3
    return img

for i in range(15):
    im = makeImg()
    im.save(f"./source/picture{i}.png")
"""
n1 = makeSourceImg()
n2 = makeSourceImg()
n3 = makeSourceImg()
nonce = [n1, n2, n3]

index = list(range(16))
shuffle(index)
e=0


"""
这里flag.png已经提前被保存在source文件夹下了，文件名也是picture{xx}.png
"""

for i in index:
    im = Image.open(f"source/picture{i}.png")
    key = nonce[randint(0, 2)]
    encImg = xorImg(key, im)
    encImg.save(f'pics/enc{e}.png')
    e+=1
