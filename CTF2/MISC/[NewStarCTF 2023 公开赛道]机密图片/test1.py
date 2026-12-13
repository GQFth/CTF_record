import binascii
import struct

with open(r"E:\ctf\CTF2\MISC\[NewStarCTF 2023 公开赛道]机密图片\secret.png", 'rb') as f:
    data_ = f.read()

# FDDA19Bh
n = 2048
for i in range(n):
    for j in range(n):
        data = data_[12: 16] + struct.pack('>i', i) + struct.pack('>i', j) + data_[24: 29]
        crc32 = binascii.crc32(data) & 0xffffffff
        if crc32 == 0xFDDA19B:
            print(f"w : {i}\nh : {j}")