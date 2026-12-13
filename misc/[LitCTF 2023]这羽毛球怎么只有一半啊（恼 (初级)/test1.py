import zlib
import struct

files = open(r'E:\ctf\misc\[LitCTF 2023]这羽毛球怎么只有一半啊（恼 (初级)\羽毛球.png', 'rb').read()
or_crc32 = hex(int(files[0x1D: 0x1D + 4].hex(), 16))

crc32 = hex(zlib.crc32(files[0xC: 0xC + 17]))
for width in range(4095):
    for highth in range(4095):
        crc32 = hex(zlib.crc32(files[12: 16] + struct.pack(">i",width) + struct.pack(">i",highth) + files[24: 29]))
        if crc32 == or_crc32:
            print("here is ur truly data:",end="")
            print(f"宽度:{width} || 高度:{highth}")

print("PNG签名:", files[0:8].hex())
print("IHDR长度:", files[0x08:0x0C].hex())
print("IHDR类型:", files[0x0C:0x10].hex())
print("当前宽度:", struct.unpack('>I', files[0x10:0x14])[0])
print("当前高度:", struct.unpack('>I', files[0x14:0x18])[0])
print("CRC位置数据:", files[0x1D:0x1D+4].hex())

# here is ur truly data:宽度:1587 || 高度:2245
with open(r'E:\ctf\misc\[LitCTF 2023]这羽毛球怎么只有一半啊（恼 (初级)\羽毛球.png', 'rb') as f:
    data = bytearray(f.read())

data[0x10:0x14] = struct.pack('>I', 1587)

data[0x14:0x18] = struct.pack('>I', 2245)

with open('羽毛球_修复.png', 'wb') as f:
    f.write(data)

print("\n=== 修复后文件头信息 ===")
fixed = open('羽毛球_修复.png', 'rb').read()
print("PNG签名:", fixed[0:8].hex())
print("IHDR长度:", fixed[0x08:0x0C].hex())
print("IHDR类型:", fixed[0x0C:0x10].hex())
print("当前宽度:", struct.unpack('>I', fixed[0x10:0x14])[0])
print("当前高度:", struct.unpack('>I', fixed[0x14:0x18])[0])
print("CRC位置数据:", fixed[0x1D:0x1D+4].hex())
