import struct
from ctypes import c_int64

flag = b''
s = b"zer0pts{********CENSORED********}"
key = [0, 4686632258374338882, 796841318371695088, 5695428477452625963, 0]

if len(s) % 8 != 0:
    count = 8 - len(s) % 8
    s += b'\x00' * count

for i in range(5):
    s_pack = struct.unpack('<Q', s[i*8:(i+1)*8])[0]
    val = c_int64(s_pack + key[i]).value
    flag += struct.pack('<Q', val)

print(flag)
  