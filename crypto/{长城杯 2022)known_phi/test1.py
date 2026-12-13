from random import randrange

from Crypto.Util.number import *
from hashlib import sha256
from gmpy2 import invert
from math import gcd, isqrt

from sympy import isprime

n = 104228256293611313959676852310116852553951496121352860038971098657350022997841589403091722735802150153734050783858816709247647536393314564077002364012463220999962114186339228164032217361145009468516448617173972835797623658266515762201804936729547278758839604969469770650218191574897316410254695420895895051693
phi = 104228256293611313959676852310116852553951496121352860038971098657350022997837434645707418205268240995284026522165519145773852565112344453740579163420312890001524537570675468046604347184376661743552799809753709321949095844960227307733389258381950812717245522599433727311919405966404418872873961877021696812800
q = 24513014442114004234202354110477737650785387286781126308169912007819
s1 = 764450933738974696530033347966845551587903750431946039815672438603
r1 = 8881880595434882344509893789458546908449907797285477983407324325035
s1 = 764450933738974696530033347966845551587903750431946039815672438603
r2 = 8881880595434882344509893789458546908449907797285477983407324325035
s2 = 22099482232399385060035569388467035727015978742301259782677969649659

def factorize_multi_prime(N, phi):
    prime_factors = set()
    factors = [N]
    while len(factors) > 0:
        N = factors[0]
        w = randrange(2, N - 1)
        i = 1
        while phi % (2 ** i) == 0:
            sqrt_1 = pow(w, phi // (2 ** i), N)
            if sqrt_1 > 1 and sqrt_1 != N - 1:
                factors = factors[1:]
                p = gcd(N, sqrt_1 + 1)
                q = N // p
                if isprime(p):
                    prime_factors.add(p)
                elif p > 1:
                    factors.append(p)
                if isprime(q):
                    prime_factors.add(q)
                elif q > 1:
                    factors.append(q)
                break
            i += 1
    return list(prime_factors)


# 2. 分解n得到4个质因子
n_factors = factorize_multi_prime(n, phi)
n_factors = sorted(n_factors)
print(f"找到 {len(n_factors)} 个质因子: {n_factors}")

# 3. 构造两条消息（关键！）
m1 = long_to_bytes(n_factors[0] + n_factors[3])
m2 = long_to_bytes(n_factors[1] + n_factors[2])
print(f"m1 = {m1}")
print(f"m2 = {m2}")

# 4. 计算消息哈希
hm1 = bytes_to_long(sha256(m1).digest())
hm2 = bytes_to_long(sha256(m2).digest())

# 5. DSA nonce重用攻击恢复私钥
# 方法1：先恢复k
k = ((hm1 - hm2) * invert(s1 - s2, q)) % q
x = ((s1 * k - hm1) * invert(r1, q)) % q

# 方法2：使用原代码中的公式（验证用）
x2 = invert(r2*s1 - r1*s2, q) * (hm1*s2 - hm2*s1) % q

print(f"\nx (方法1) = {x}")
print(f"x (方法2) = {x2}")
assert x == x2, "两种方法结果不一致！"

# 6. 输出flag
flag = long_to_bytes(x)
print(f"\nFlag: {flag.decode('utf-8')}")