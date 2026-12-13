from Crypto.Util.number import *
import gmpy2

e = 65537
n = 700612512827159827368074182577656505408114629807
c = 122622425510870177715177368049049966519567512708

# factordb.com
p = 715800347513314032483037
q = n // p

phi = (p - 1) * (q - 1)
d = inverse(e, phi)
m = gmpy2.powmod(c, d, n)
print(long_to_bytes(m).decode())