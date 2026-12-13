import hashlib
from Crypto.Util.number import *
n = 98554799767

p = 0
for i in range(3, int(n ** 0.5) + 1, 2):
    if n % i == 0:
        p = n
        break

q = n // p
if p > q:
    p, q = q, p

new_num = str(p) + str(q)
md5_hash = hashlib.md5(new_num.encode()).hexdigest()
print(new_num)
print(md5_hash)