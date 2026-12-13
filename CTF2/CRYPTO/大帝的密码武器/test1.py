from Crypto.Util.number import *

s = "FRPHEVGL"
s_c = "ComeChina"

s = list(map(ord, s))
for j in range(26):
    for i in range(len(s)):
        s[i] += 1
        if s[i] > ord('Z'):
            s[i] -= ord('Z') - ord('A') + 1

    print(j + 1, ''.join(map(chr, s)))


# 13 SECURITY

for c in map(ord, s_c):
    c += 13
    if c > ord('z'):
        c = c % (ord('z') + 1) + ord('a')
    print(chr(c), end = '')