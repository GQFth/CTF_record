from secret import flag
from random import getrandbits
from string import *

def encrypt(message,a,b,m):
    # 对输入 message 的每一个字节i (整数 0-255) 进行交换
    return bytes([(i*a+b)%m for i in message])
    # encrypted_byte = (i * a + b) mod m
    # 这里的 m 是 1 << 8 = 256
    # 最后 准换为 bytes 返回

a,b = getrandbits(4),getrandbits(8)
# 随机生成非负数 4 位 (0 - 15) 和 8 位 (0 - 255)
print(f'c = {encrypt(flag,a,b,1<<8)}')

# c = b'y\xba\xba\xea\xc7\x11\xc2\xc7\xcb\xd8ZV\xd8ZVp\xb1\xb1\xd8\x19\xa4V\xa4\x19\x8aM\xa83g\xd8&\x19\xdc'
