from Crypto.Util.number import *
from gmpy2 import *

n = 3454083680130687060405946528826790951695785465926614724373
e = 3
c = 1347530713288996422676156069761604101177635382955634367208

# m = gmpy2.iroot(c, e)[0]
# print(long_to_bytes(m))

# for k in range(1, 10000000):
#     cand = c + k * n
#     m, exact = gmpy2.iroot(cand, e)
#     if exact:
#         flag = long_to_bytes(m)
#         break
# else:
#     print("EROOR")


n = 3454083680130687060405946528826790951695785465926614724373
e = 3
c = 1347530713288996422676156069761604101177635382955634367208
#gcd(m, n) = 1
P1 = 17100682436035561357
P2 = 17172929050033177661
P3 = 11761833764528579549

phi=(P3-1) * (P2-1)
d=gmpy2.invert(e,phi)
m=pow(c,d, P3 * P2)
print(long_to_bytes(m))