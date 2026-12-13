from Crypto.Util.number import *

def convert(m):
    m = m ^ m >> 13
    m = m ^ m << 9 & 2029229568
    m = m ^ m << 17 & 2245263360
    m = m ^ m >> 19
    return m

c1 = 0x641460a9
c2 = 0xe3953b1a
c3 = 0xaa21f3a2
def decode_(c):
    x = c
    while (x := convert(x)) != c:
        x_ = x
    return hex(x_)[2:]

print(decode_(c1) + decode_(c2) + decode_(c3))