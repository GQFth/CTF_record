from pwn import *

s = [180, 136, 137, 147, 191, 137, 147, 191, 148, 136, 133, 191, 134, 140, 129, 135, 191, 65]

ans = []
res = ""

for c in s:
    ans.append(c - 64 ^ 32)
    res += chr(ans[-1])

print(res)  