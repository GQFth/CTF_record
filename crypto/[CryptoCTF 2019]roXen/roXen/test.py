from math import isqrt
import sys

n = 0x3ff77ad8783e006b6a2c9857f2f13a9d896297558e7c986c491e30c1a920512a0bad9f07c5569cf998fc35a3071de9d8b0f5ada4f8767b828e35044abce5dcf88f80d1c0a0b682605cce776a184e1bcb8118790fff92dc519d24f998a9c04faf43c434bef6c0fa39a3db7452dc07ccfced9271799f37d91d56b5f21c51651d6a9a41ee5a8af17a2f945fac2b1a0ea98bc70ef0f3e37371c9c7b6f90d3d811212fc80e0abcd5bbefe0c6edb3ca6845ded90677ccd8ff4de2c747b37265fc1250ba9aa89b4fd2bdfb4b4b72a7ff5b5ee67e81fd25027b6cb49db610ec60a05016e125ce0848f2c32bff33eed415a6d227262b338b0d1f3803d83977341c0d3638f

# 计算 n 的位数
nbits = n.bit_length()
print(f"n bits: {nbits}")

# 枚举可能的 p 长度
for l in range(nbits//2 - 10, nbits//2 + 10):
    s = (1 << l) + 31336
    delta = s*s - 4*n
    if delta > 0:
        sqrt_delta = isqrt(delta)
        if sqrt_delta * sqrt_delta == delta:
            p = (s - sqrt_delta) // 2
            q = s - p
            if p > 0 and q > 0 and p*q == n:
                print(f"l={l}")
                print(f"p={p}")
                print(f"q={q}")
                break
else:
    print("false")
    
    # 尝试另一种可能性：也许 p+q = 2^l + 31337
    print("\nTrying p+q = 2^l + 31337")
    for l in range(nbits//2 - 10, nbits//2 + 10):
        s = (1 << l) + 31337
        delta = s*s - 4*n
        if delta > 0:
            sqrt_delta = isqrt(delta)
            if sqrt_delta * sqrt_delta == delta:
                p = (s - sqrt_delta) // 2
                q = s - p
                if p > 0 and q > 0 and p*q == n:
                    print(f"l={l}")
                    print(f"p={p}")
                    print(f"q={q}")
                    break
    else:
        print("false")