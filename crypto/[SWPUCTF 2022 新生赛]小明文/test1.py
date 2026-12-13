from Crypto.Util.number import *
import gmpy2

e = 3
c = 128198926274489803523728445192921664
m = gmpy2.iroot(c, e)[0]

print(m)
print(long_to_bytes(m).decode())