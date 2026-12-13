from Crypto.Util.number import *
from Crypto.PublicKey import RSA
from itertools import product
import sympy
path = r"E:\ctf\crypto\[0ctf 2016]rsa"
pub = open(path + '\\public.pem', 'rb').read()
private_key = RSA.import_key(pub)

e = private_key.e
n = private_key.n
c = bytes_to_long(open(path + '\\flag.enc', 'rb').read())
print(f'n = {n}\nnbit = {len(bin(n)) - 2}')
print(f'e = {e}\nc = {c}')
# n = 23292710978670380403641273270002884747060006568046290011918413375473934024039715180540887338067
# nbit = 314
# e = 3
# c = 2485360255306619684345131431867350432205477625621366642887752720125176463993839766742234027524
p = 32581479300404876772405716877547
q = 27038194053540661979045656526063
r = 26440615366395242196516853423447
phi = (p - 1) * (q - 1) * (r - 1)

# 太慢了用不了， 用sage
# def solve_3mod(p, c):
#     roots = []
#     for x in range(p):
#         # 求 x^3 ≡ c (mod p)
#         if pow(x, 3, p) == c % p:
#             roots.append(x)
#     return roots
# lp = solve_3mod(p, c)
