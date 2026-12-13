from Crypto.Util.number import getPrime, bytes_to_long
from sympy import nextprime
import random

flag = b"flag{*****************}"
m = bytes_to_long(flag)

# 1. 生成主模数 N1
p = getPrime(512)
q = nextprime(p + random.randint(1000, 50000))
N1 = p * q

# 2. 生成辅助模数 N2（工程师为了省事，复用了部分参数）
r = getPrime(512)
N2 = p * r

# 3. 选取两对加密指数
e_product = 1485  # e1 * e2 = 1485，且 gcd(e1, e2) == 1
# 注意：源码中未直接打印 e1 和 e2，已知 e1 < e2
c1 = pow(m, e1, N1)
c2 = pow(m, e2, N1)

# 4. 额外的干扰输出
noise = pow(1337, 65537, N2)

print(f"N1 = {N1}")
print(f"N2 = {N2}")
print(f"c1 = {c1}")
print(f"c2 = {c2}")
print(f"noise = {noise}")