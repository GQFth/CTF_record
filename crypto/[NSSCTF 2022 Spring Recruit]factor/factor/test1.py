from Crypto.Util.number import *
import gmpy2
import sympy
import hashlib
from math import *

# 感觉 facortion 直接求p, q好轮椅啊

n = 240546297453496858231088405356129350257
pq = sympy.factorint(n)
p, q = pq.keys()

# 用费马分解写一下
# n = x ^ 2 - y ^ 2 = (x + y) * (x - y)
# 但是这里p 和 q 太大， 就不算了
def ferma(n):
    a = isqrt(n)
    b2 = a * a - n

    while b2 < 0 or not gmpy2.is_square(b2):
        a += 1
        b2 = a * a - n
    
    b = isqrt(b2)
    p1 = a - b
    q1 = a + b
    return p1, q1

# p1, q1 = ferma(n)

print('p = ', p,  'q = ', q)
# print('p1 = ', p1, 'q1 = ', q1)

# md5(x) x 必须是 16 进制。
ans = hashlib.md5(str(min(p, q) + max(p, q)).encode()).hexdigest()
print(ans)