from Crypto.Util.number import *
import hashlib

p = 1325465431
q = 152317153
e = 65537

phi = (p - 1) * (q - 1)
m = pow(e, -1, phi)
print(m)

m = hashlib.md5(str(m).encode()).hexdigest()
print(m)