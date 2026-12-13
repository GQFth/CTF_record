from Crypto.Util.number import *
import gmpy2
import sympy
import fractions
import math

n = 625718246679843150194146350359795658237410693353450690028041
c = 118795719073790634455854187484104547013000179946116068066473
e = 0x10001


# q = 768780063730500942699787302253
# p = 813910604866037851538498611597

n_l = len(str(n))
print(n_l)

bits = n.bit_length()
print(bits)

# 有点慢， 写个费马
# p, q = sympy.factorint(n).keys()

# print(p, q)


def fermat(n):
    a = math.isqrt(n)
    while True:
        b2 = a * a - n
        if b2 < 0:
            a += 1
            continue
        b = math.isqrt(b2)
        if b * b == b2:
            return a - b, a + b
        a += 1

p, q = fermat(n)
print(p, q)