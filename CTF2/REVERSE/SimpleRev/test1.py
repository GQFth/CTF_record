from pwn import *

text = "killshadow"
key = list("ADSFKNDCLS")


# 转成小写
v3 = 0
v5 = len(key)
for i in range(v5):
    if ord(key[v3 % v5]) > 64 and ord(key[v3 % v5]) <= 90:
        key[i] = chr(ord(key[v3 % v5]) + 32)
    v3 += 1
print(''.join(key))

print(chr(97), chr(122), chr(65), chr(90))

flag = ""
v3 = 0
for c in text:
    char_ = key[v3 % v5]
    p_val = (ord(c) + ord(char_) - 155) % 26 + 97
    flag += chr(p_val)
    v3 += 1

print(flag)