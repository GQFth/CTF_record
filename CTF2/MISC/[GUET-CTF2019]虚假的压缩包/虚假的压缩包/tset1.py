from Crypto.Util.number import *

p = 3
q = 11
e = 3
c = 26

n = p * q
phi = (p - 1) * (q - 1)
d = pow(e, -1, phi)
m = pow(c, d, n)

print(m)