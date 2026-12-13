from Crypto.Util.number import *
import gmpy2


def crt(remainders, moduli):
    if len(remainders) != len(moduli):
        raise ValueError("长度不同")
    M = 1
    for m in moduli:
        M *= m
    
    res = 0
    for ri, mi in zip(remainders, moduli):
        Mi = M // mi
        inv = gmpy2.invert(Mi, mi)
        res += ri * Mi * inv
    
    return res % M, M

nums = list(map(int, input().split()))
ans = ''
for i in range(0, len(nums), 4):
    p, q, c1, c2 = nums[i : i + 4]
    m, M = crt([c1, c2], [p, q])
    while True:
        try:
            long_to_bytes(m).decode()
            break
        except:
            m += M
    ans = bin(m)[2:].zfill(32) + ans
flag = int(ans, 2)
print(long_to_bytes(flag))