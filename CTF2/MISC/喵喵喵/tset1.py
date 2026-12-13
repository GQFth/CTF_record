import os
import binascii
import struct

with open(r"E:\ctf\CTF2\MISC\喵喵喵\flag.png", 'rb') as f:
    data_ = f.read()

for i in range(2000):
    for j in range(2000):
        data = data_[12: 16] + struct.pack('>i', i) + struct.pack('>i', j) + data_[24: 29]
        crc32 = binascii.crc32(data) & 0xffffffff
        if crc32 == 0x9BF1293B:
            print(i, j)
            print('hex:', hex(i), ' ', hex(j))