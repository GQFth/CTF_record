from pwn import *
import gmpy2
import hashlib
import itertools
import re

context(os = 'linux', log_level = 'debug')
cnt = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"

# sha256(XXXX+biefKcV7szVhjn7N) == 4b3ab25851d90031980d50dcd61cb81008866396d5ebdec140bc714e652f86d1
# s = "Vr3X9aT8BQ5gMFRp"
# sha256_s = "f1eb2a66661a93649413037cdbc6b358c3745307b46399b05070285064fe51a9"
# cnt = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"

p = remote('node5.anna.nssctf.cn', '27203')

p.recvuntil(b'sha256(XXXX+')
s = p.recvuntil(b')')[:-1]
s = s.decode()

p.recvuntil(b'== ')
sha256_s = p.recvuntil(b'\n')[:-1]
sha256_s = sha256_s.decode()

print(s)
print(sha256_s)


for c in itertools.product(cnt, repeat=4):
    xxxx = ''.join(c)
    n_s = xxxx + s
    n_shs = hashlib.sha256(n_s.encode()).hexdigest()
    if n_shs == sha256_s:
        print(xxxx)
        p.sendlineafter(b':', xxxx)
        break

for _ in range(100):
    p.recvline()
    p.recvuntil(b' ')
    now_s = p.recvuntil(b'=')[:-2]
    print(now_s)
    ans = str(eval(now_s)).encode()
    p.sendlineafter(b'?\n', ans)
    # p.recvline()
p.recvall()