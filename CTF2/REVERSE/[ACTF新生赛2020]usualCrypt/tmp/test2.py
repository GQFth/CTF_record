import base64
import string
from typing import *

def get_m():
    s = "zMXHz3TIgnxLxJhFAdtZn2fFk3lYCrtPC2l9"
    s = list(s)
    res = ""
    for c in map(ord, s):
        if c >= 97 and c <= 122:
            res += chr(c - 32)
        elif c >= 65 and c <= 90:
            res += chr(c + 32)
        else:
            res += chr(c)
    print(res)
    return res

s = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"
s = list(s)
cnt = {}
for c in s:
    cnt[c] = c
res = 6
while (res < 15):
    a = cnt[s[res]]
    cnt[s[res]] = cnt[s[res + 10]]
    cnt[s[res + 10]] = a
    res += 1
print(cnt)
s = list(cnt[c] for c in s)
print(''.join(s))

# 密文
m = get_m()
# 根据得到的字典, 逐个字符读取密文, 将当前字符改为字典中对应的字符, 然后解码.
flag = list(cnt[c] for c in m)

print(base64.b64decode(''.join(flag).encode()).decode())