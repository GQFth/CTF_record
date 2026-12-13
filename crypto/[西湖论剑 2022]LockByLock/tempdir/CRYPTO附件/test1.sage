from pwn import *
from Crypto.Util.number import *
from gmpy2 import *

r = remote("node4.anna.nssctf.cn",27745)

#part1 get msg about flag
r.recvuntil(b"Alice: locked msg1 = ")
m1 = int(r.recvline().strip().decode())
r.recvuntil(b"Bob: locked msg2 = ")
m12 = int(r.recvline().strip().decode())
r.recvuntil(b"Alice: unlocked msg3 = ")
m2 = int(r.recvline().strip().decode())

#part2 get n,send 2 and 4
r.sendline(b"2")
r.recvuntil(b"Alice: locked msg1 = ")
s1 = int(r.recvline().strip().decode())
r.recvuntil(b"Bob: locked msg2 = ")
s12 = int(r.recvline().strip().decode())
r.recvuntil(b"Alice: unlocked msg3 = ")
s2 = int(r.recvline().strip().decode())

r.sendline(b"4")
r.recvuntil(b"Alice: locked msg1 = ")
t1 = int(r.recvline().strip().decode())
r.recvuntil(b"Bob: locked msg2 = ")
t12 = int(r.recvline().strip().decode())
r.recvuntil(b"Alice: unlocked msg3 = ")
t2 = int(r.recvline().strip().decode())

def clear_small_factors(num):
    for i in range(2,10000):
        while(num % i == 0):
            num //= i
    return num
n = clear_small_factors(GCD(s1^2-t1,s2^2-t2))

#part3 DLP
F = Zmod(n)
e1 = discrete_log_lambda(F(t1),F(4),(10^14, 10^15))
e2 = discrete_log_lambda(F(t2),F(4),(10^14, 10^15))

d,x,y = gcdext(e1,e2)
flag = pow(m1,x,n)*pow(m2,y,n) % n
print(long_to_bytes(int(flag)))

#NSSCTF{9be90567-ffcd-400a-971f-b906f5d73706}