from Crypto.Util.number import *
import gmpy2
import math
import sympy

n = 177269125756508652546242326065138402971542751112423326033880862868822164234452280738170245589798474033047460920552550018968571267978283756742722231922451193
c = 47718022601324543399078395957095083753201631332808949406927091589044837556469300807728484035581447960954603540348152501053100067139486887367207461593404096
e = 65537
nbit = 64

# 已知
# PP = int(str(p) + str(p) + str(q) + str(q))
# QQ = int(str(q) + str(q) + str(p) + str(p))
# n = PP * QQ

def decryRSA(c, p, q, e):
    return long_to_bytes(pow(c, inverse(e, (p - 1) * (q - 1)), p * q))

def solve(n, c):
    high = str(n)[:18]
    low = str(n)[-18:]
    for i in range(10000):
        pq = int(high + str(i) + low)
        roots = factor(pq)
        if len(roots)