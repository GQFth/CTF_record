import zlib
import struct

file_name = r"E:\ctf\CTF2\MISC\[湖南省赛2019]Findme\Findme\1.png"
with open(file_name, 'rb') as f:
    all_b = f.read()
    crc3key = int(all_b[29: 33].hex(), 16)
    data = bytearray(all_b[12: 29])
    n = 4095
    for w in range(n):
        width = bytearray(struct.pack('>i', w))
        for h in range(n):
            height = bytearray(struct.pack('>i', h))
            for x in range(4):
                data[x + 4] = width[x]
                data[x + 8] = height[x]
            crc3result = zlib.crc32(data) & 0xffffffff
            if crc3key == crc3result:
                print(f"宽为: {hex(w)}\n高为: {hex(h)}")
                exit(0)