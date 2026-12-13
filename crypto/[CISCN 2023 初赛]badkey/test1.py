from pwn import *
from Crypto.Util.number import *
import gmpy2
import hashlib
import itertools



def solve_pq():
    e = 65537
    while True:
        p = int(getPrime(512))
        m = inverse(e, p - 1)
        temp = (e * m * p - 1) // (p - 1)
        for k in range(1, e + 1):
            if temp % k == 0:
                q = temp // k + 1
                if isPrime(q) and q.bit_length() == 512:
                    print(f'p = {p}\nq = {q}')
                    return p, q
# p_, q_ = solve_pq()
p_ = 8382172216884728329861944178273715644425145007724540440716171810384369002830881866337157892946531321999851171657317809821523527683050173966841997500119421
q_ = 7638042788681614631030937525577056459627290150480367482133544642763440105417718433968898823544578963268491333559792690013281909475033037581956407745058961



context(os = 'linux', log_level = 'debug')
cnt = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"

p = remote('node4.anna.nssctf.cn', '21277')

p.recvuntil(b'sha256(XXXX+')
s = p.recvuntil(b')')[:-1]
s = s.decode()

p.recvuntil(b'== ')
sha256_s = p.recvuntil(b'\n')[:-1]
sha256_s = sha256_s.decode()

print(f'{s}\n{sha256_s}')

for c in itertools.product(cnt, repeat = 4):
    xxxx = ''.join(c)
    n_s = xxxx + s
    n_shs = hashlib.sha256(n_s.encode()).hexdigest()
    if n_shs == sha256_s:
        print(xxxx)
        p.sendline(xxxx)
        break

p.sendline(str(p_))
p.sendline(str(q_))
p.recvall()