from PIL import Image
from Crypto.Util.number import *
from random import shuffle, randint, getrandbits

flagImg = Image.open(r'E:\ctf\crypto\[HGAME 2023 week1]兔兔的车票\pics\enc0.png')
width = flagImg.width
height = flagImg.height

def xorImg(keyImg, sourceImg):
    img = Image.new('RGB', (width, height))
    for i in range(height):
        for j in range(width):
            p1, p2 = keyImg.getpixel((j, i)), sourceImg.getpixel((j, i))
            img.putpixel((j, i), tuple(p1[k] ^ p2[k] for k in range(3)))
    return img

import os
from tqdm import *

path_ = r'E:\ctf\crypto\[HGAME 2023 week1]兔兔的车票\pics'

for i in range(16):
    for j in range(i + 1, 16):
        imi = Image.open(os.path.join(path_, f'enc{i}.png'))
        imj = Image.open(os.path.join(path_, f'enc{j}.png'))
        encImg = xorImg(imi, imj)
        encImg.save(os.path.join(path_, f'flag/flag{i}-{j}.png'))