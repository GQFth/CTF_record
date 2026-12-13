from Crypto.Util.number import *
from gmpy2 import *
from secret import flag

m = bytes_to_long(flag)
e = 65537
p = getPrime(512)
q = next_prime(p ^ (1 << 512) - 1 ^ bytes_to_long(b'Xennymeiyouxiaojiji'))
n = p * q
c = powmod(m, e, n)

print('n =', n)
print('c =', c)