import base64
from Crypto.Util.number import *

s = "=Z2KqkyJnu1IKMIIHgyJDO1GBkRGCWIFWqxFSEHFXS0C/NxC80GB54mC9DQA0RGZ"

ans = base64.b64decode(s[::-1].translate(str.maketrans("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz", "NOPQRSTUVWXYZABCDEFGHIJKLMnopqrstuvwxyzabcdefghijklm"))).decode()
tmp = ''.join([chr(ord(ch) - i) for i, ch in enumerate(ans)])

i = 0
while i < len(tmp):
    x = int(tmp[i: i + 3])
    if 100 <= x <= 126:
        print(chr(x), end = "")
        i += 3
    else:
        print(chr(int(tmp[i: i+ 2])), end="")
        i += 2