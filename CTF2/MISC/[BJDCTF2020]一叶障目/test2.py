import zlib
import struct

with open(r"E:\ctf\CTF2\MISC\[BJDCTF2020]一叶障目\1.png", 'rb') as f:
    data_ = f.read()

data = bytearray(data_[12: 29])
crc32key = int.from_bytes(data_[29: 33], byteorder = 'big')

n = 4096

for w in range(n):
    width = bytearray(struct.pack('>i', w))
    data[4: 8] = width
    for h in range(n):
        hight = bytearray(struct.pack('>i', h))
        data[8: 12] = hight
        crc32result = zlib.crc32(data)
        if crc32result == crc32key:
            print(f"real_width = {width.hex()}, real_hight = {hight.hex()}")
            exit()