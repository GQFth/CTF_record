from pwn import *

s = [4, 5, 6, 7, 8, 9, 10, 11, 12, 9, 13, 14, 15, 16, 17, 18, 19, 20, 10, 21, 22, 23, 24]

for i in range(len(s) - 2, -1, -1):
    s[i] = s[i] ^ s[i + 1]
    print(chr(s[i]))

flag = ''
for i in range(len(s)):
    flag += chr((s[i] - i) % 128)

print(flag)