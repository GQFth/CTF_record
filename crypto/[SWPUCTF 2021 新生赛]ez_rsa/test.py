from pwn import *
import hashlib

p = 1325465431
q = 152317153
# n = p * q
e = 65537
phi = (p - 1) * (q - 1)
# e * d ≡ 1 (mod phi)

d = pow(e, -1, phi)
m = hashlib.md5(str(d).encode()).hexdigest()
print(m)