from Crypto.Util.number import *
import gmpy2

p=1458769258361
q=4556983871563
e=17
phi = (p - 1) * (q - 1)
d = gmpy2.powmod(e, -1, phi)

print(d)