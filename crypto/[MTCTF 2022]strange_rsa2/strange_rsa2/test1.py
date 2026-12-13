from Crypto.Util.number import *
from numpy import fmod
from sympy import PolynomialRing
import re
import ast

def gcdf(g1, g2):
    """
    返回g1, g2两个多项式的最大公因式。可以避免直接使用gcd时需要保证n为素数的限制。
    """
    try:
        while g2:
            g1, g2 = g2, g1 % g2
    except:
        pass
    return g1.monic()
# 由strange_rsa1所得
flag1 = b'flag{a5537b232c1ab750e0db61ec352504a301b7b212}'
k = bytes_to_long(flag1)

with open(r"E:\ctf\crypto\[MTCTF 2022]strange_rsa2\strange_rsa2\output.txt") as f:
    lines = f.readlines()
n = int(re.search(r'\d+', lines[0]).group())
c = int(re.search(r'\d+', lines[1]).group())
gift = ast.literal_eval(lines[2].split('=', 1)[1].strip())

poly1 = gift[0]
poly2 = gift[1]

P = PolynomialRing(fmod(n), 'r')
r = P.gen()
f1 = sum([poly1[i] * pow(r, i) for i in range(len(poly1))])
f2 = sum([poly2[i] * pow(k * r, i) for i in range(len(poly2))])

gcd_result = gcdf(f1, f2)
# print(gcd_result)
a = -gcd_result[0]
# print(f"a = {a}")
p = int(GCD(int(f1(a)), n))
q = n // p
d = inverse(65537, (p - 1) * (q - 1))
print(long_to_bytes(pow(c, d, n)))