from Crypto.Util.number import *
import base64
res = b''
enc = [0x51670536, 0x5E4F102C, 0x7E402211, 0x7C71094B, 0x7C553F1C, 0x6F5A3816]
for num in enc:
    x = num ^ 0x12345678
    t = x.to_bytes(4, byteorder='little')
    y = t.decode('utf-8')
    print(y, end='')
