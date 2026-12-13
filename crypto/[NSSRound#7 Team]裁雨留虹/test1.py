from pwn import *
from Crypto.Util.number import *
import gmpy2

context(os = 'linux', log_level = 'debug')
io = remote('node5.anna.nssctf.cn', '20155')

n = eval(io.recvline().decode()[4:])
c = eval(io.recvline().decode()[4:])

p_h = int((2^512 + int(sqrt(pow(2^512,2) - 4*n))) // 2)
P.<x> = PolynomialRing(Zmod(n))

f = p_h + x
res = f.small_roots(X=2^155,beta=0.5)
print(res)
p = ZZ(f(res[0]))
assert is_prime(p)
q = n // p

d = pow(65537,-1,(p-1)*(q-1))
m = pow(c,d,n)
print(bytes.fromhex(hex(m)[2:]))