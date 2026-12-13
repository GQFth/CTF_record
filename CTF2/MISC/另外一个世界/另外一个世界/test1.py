import struct
import zlib
import os

with open(r"E:\ctf\CTF2\MISC\另外一个世界\另外一个世界\monster.jpg", 'rb') as f:
    data_ = f.read()


n = 2048
for i in range(n):
    for j in range(n):
        pass